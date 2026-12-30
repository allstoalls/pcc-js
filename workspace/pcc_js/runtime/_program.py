# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_js.runtime.units.runtime_source import intl_date_time_format_67e5d5357d as unit_0a6bd290a948
from pcc_js.runtime.units.runtime_source import decorators_2cae6c2710 as unit_1165fc0d5f66
from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
from pcc_js.runtime.units.runtime_source import grapheme_break_table_7b1895b82f as unit_2c61c2303840
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
from pcc_js.runtime.units.runtime_source import number_radix_df7785892e as unit_4f29d38dbbfe
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
from pcc_js.runtime.units.compiler import secure_entropy_321df74220 as unit_52c46920150d
from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
from pcc_js.runtime.units.runtime_source import private_fields_6e200e0c66 as unit_82fe66313db2
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_9 as unit_8a73b480b428
from pcc_js.runtime.units.runtime_source import jsx_25e8e43c2a as unit_8b67329c2df2
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
from pcc_js.runtime.units.runtime_source import uri_component_4e42414345 as unit_9740c4ec9700
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
from pcc_js.runtime.units.runtime_source import intl_time_zones_7c8137a87a as unit_a15cf9477fc1
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
from pcc_js.runtime.units.runtime_source import async_generator_e0f8d319fe as unit_de5d9bd8d77f
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
from pcc_js.runtime.units.runtime_source import date_be0a698d8c as unit_e5eebd9d5d41
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
from pcc_js.runtime.units.runtime_source import dynamic_scope_5ca393ba81 as unit_f957848ece40
from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1 = _Cell(value_1, True)
        state._global_roots.append(state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1)
        value_2 = _roots.keep(None)
        state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98 = _Cell(value_2, True)
        state._global_roots.append(state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98)
        value_3 = _roots.keep('')
        state.global_t2p_rt_unicode_properties_ts_unicodeUppe_16bb16e18b = _Cell(value_3, True)
        state._global_roots.append(state.global_t2p_rt_unicode_properties_ts_unicodeUppe_16bb16e18b)
        value_4 = _roots.keep('')
        state.global_t2p_rt_unicode_properties_ts_unicodeLowe_a12578e6a9 = _Cell(value_4, True)
        state._global_roots.append(state.global_t2p_rt_unicode_properties_ts_unicodeLowe_a12578e6a9)
        value_5 = _roots.keep('')
        state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b = _Cell(value_5, True)
        state._global_roots.append(state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b)
        value_6 = _roots.keep(0.0)
        state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c = _Cell(value_6, True)
        state._global_roots.append(state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c)
        value_7 = _roots.keep(0.0)
        state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364 = _Cell(value_7, True)
        state._global_roots.append(state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364)
        value_8 = _roots.keep(None)
        state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61 = _Cell(value_8, True)
        state._global_roots.append(state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61)
        value_9 = _roots.keep(None)
        state.global_t2p_rt_core_ts_executionScope_2295____c13518979b = _Cell(value_9, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_executionScope_2295____c13518979b)
        value_10 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6 = _Cell(value_10, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6)
        value_11 = _roots.keep(_storage._zero_dd13e61ea76522())
        state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590 = _Cell(value_11, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590)
        value_12 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d = _Cell(value_12, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d)
        value_13 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_typeErrorClassCache_14440_0a83c92411 = _Cell(value_13, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_typeErrorClassCache_14440_0a83c92411)
        value_14 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_rangeErrorClassCache_1449_19c7be5dd5 = _Cell(value_14, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_rangeErrorClassCache_1449_19c7be5dd5)
        value_15 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_syntaxErrorClassCache_145_a626c02747 = _Cell(value_15, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_syntaxErrorClassCache_145_a626c02747)
        value_16 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_uriErrorClassCache_14614__942e8b29c3 = _Cell(value_16, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_uriErrorClassCache_14614__942e8b29c3)
        value_17 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_referenceErrorClassCache__64e0de78be = _Cell(value_17, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_referenceErrorClassCache__64e0de78be)
        value_18 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_mapClassCache_14732____3abbbecb2f = _Cell(value_18, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_mapClassCache_14732____3abbbecb2f)
        value_19 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_setClassCache_14783____eb0892889d = _Cell(value_19, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_setClassCache_14783____eb0892889d)
        value_20 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_objectGlobalCache_14834___89f0078b22 = _Cell(value_20, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_objectGlobalCache_14834___89f0078b22)
        value_21 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_arrayGlobalCache_14889____51c139ad2b = _Cell(value_21, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_arrayGlobalCache_14889____51c139ad2b)
        value_22 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_mathGlobalCache_14943____146112f310 = _Cell(value_22, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_mathGlobalCache_14943____146112f310)
        value_23 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_numberGlobalCache_14996___f202fdcc17 = _Cell(value_23, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_numberGlobalCache_14996___f202fdcc17)
        value_24 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_stringGlobalCache_15051___4d2a06d934 = _Cell(value_24, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stringGlobalCache_15051___4d2a06d934)
        value_25 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_booleanGlobalCache_15106__a82e2fe21f = _Cell(value_25, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_booleanGlobalCache_15106__a82e2fe21f)
        value_26 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_parseIntCache_15162____146fa10710 = _Cell(value_26, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_parseIntCache_15162____146fa10710)
        value_27 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_parseFloatCache_15213____51f5f0cc5c = _Cell(value_27, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_parseFloatCache_15213____51f5f0cc5c)
        value_28 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_isNaNCache_15266____00028525a9 = _Cell(value_28, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_isNaNCache_15266____00028525a9)
        value_29 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_isFiniteCache_15314____560dfe7454 = _Cell(value_29, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_isFiniteCache_15314____560dfe7454)
        value_30 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_functionConstructorCache__959e064fbb = _Cell(value_30, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_functionConstructorCache__959e064fbb)
        value_31 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_asyncFunctionConstructorC_ecd617f17c = _Cell(value_31, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asyncFunctionConstructorC_ecd617f17c)
        value_32 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_generatorFunctionPrototyp_ac55277b23 = _Cell(value_32, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_generatorFunctionPrototyp_ac55277b23)
        value_33 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_a7215c193f = _Cell(value_33, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_a7215c193f)
        value_34 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_nextSymbolHash_16208____c69aeb4573 = _Cell(value_34, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_nextSymbolHash_16208____c69aeb4573)
        value_35 = _roots.keep(None)
        state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab = _Cell(value_35, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab)
        value_36 = _roots.keep(None)
        state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed = _Cell(value_36, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed)
        value_37 = _roots.keep(None)
        state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23 = _Cell(value_37, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23)
        value_38 = _roots.keep(None)
        state.global_t2p_rt_core_ts_indexedCollections_27959__587770f557 = _Cell(value_38, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_indexedCollections_27959__587770f557)
        value_39 = _roots.keep(None)
        state.global_t2p_rt_core_ts_jsTypedArrayNames_52972___b9a4e58b08 = _Cell(value_39, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_jsTypedArrayNames_52972___b9a4e58b08)
        value_40 = _roots.keep(None)
        state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657 = _Cell(value_40, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657)
        value_41 = _roots.keep(None)
        state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08 = _Cell(value_41, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08)
        value_42 = _roots.keep(None)
        state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_f51472aedd = _Cell(value_42, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_f51472aedd)
        value_43 = _roots.keep(None)
        state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b = _Cell(value_43, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b)
        value_44 = _roots.keep(None)
        state.global_t2p_rt_core_ts_moduleFunctionNames_71079_df33442aa7 = _Cell(value_44, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_moduleFunctionNames_71079_df33442aa7)
        value_45 = _roots.keep(None)
        state.global_t2p_rt_core_ts_moduleFunctionValues_7114_5116781937 = _Cell(value_45, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_moduleFunctionValues_7114_5116781937)
        value_46 = _roots.keep(None)
        state.global_t2p_rt_core_ts_compiledFunctionBodies_74_f67bc98bb8 = _Cell(value_46, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_compiledFunctionBodies_74_f67bc98bb8)
        value_47 = _roots.keep(None)
        state.global_t2p_rt_core_ts_scopeCompiler_76303____52087af8c7 = _Cell(value_47, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_scopeCompiler_76303____52087af8c7)
        value_48 = _roots.keep(None)
        state.global_t2p_rt_core_ts_nativeAllocators_83418____57a834d471 = _Cell(value_48, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_nativeAllocators_83418____57a834d471)
        value_49 = _roots.keep(None)
        state.global_t2p_rt_core_ts_sourceDerivedClasses_8599_6415206a74 = _Cell(value_49, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_sourceDerivedClasses_8599_6415206a74)
        value_50 = _roots.keep(None)
        state.global_t2p_rt_core_ts_errorPrototype_103579____3349e0a73e = _Cell(value_50, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_errorPrototype_103579____3349e0a73e)
        value_51 = _roots.keep(None)
        state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23 = _Cell(value_51, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23)
        value_52 = _roots.keep(None)
        state.global_t2p_rt_core_ts_errorStacks_105293____0c4141415e = _Cell(value_52, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_errorStacks_105293____0c4141415e)
        value_53 = _roots.keep(None)
        state.global_t2p_rt_core_ts_absentStack_105361____64a90f4f68 = _Cell(value_53, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_absentStack_105361____64a90f4f68)
        value_54 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_stackGetter_106710____221d7eb169 = _Cell(value_54, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stackGetter_106710____221d7eb169)
        value_55 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_stackSetter_106759____7e5aa9d76a = _Cell(value_55, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stackSetter_106759____7e5aa9d76a)
        value_56 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_suppressedErrorConstructo_0ac208c414 = _Cell(value_56, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_suppressedErrorConstructo_0ac208c414)
        value_57 = _roots.keep(None)
        state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d = _Cell(value_57, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d)
        value_58 = _roots.keep(None)
        state.global_t2p_rt_core_ts_wellKnownSymbols_115564___43dfbfdcf3 = _Cell(value_58, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_wellKnownSymbols_115564___43dfbfdcf3)
        value_59 = _roots.keep(None)
        state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9 = _Cell(value_59, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9)
        value_60 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_symbolGlobalCache_115711__5b5030eeb6 = _Cell(value_60, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_symbolGlobalCache_115711__5b5030eeb6)
        value_61 = _roots.keep(None)
        state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea = _Cell(value_61, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea)
        value_62 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_bigintGlobalCache_138519__bfbdbba817 = _Cell(value_62, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_bigintGlobalCache_138519__bfbdbba817)
        value_63 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148209____4002a2da9f = _Cell(value_63, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148209____4002a2da9f)
        value_64 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__7c4d909b0f = _Cell(value_64, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__7c4d909b0f)
        value_65 = _roots.keep(None)
        state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0 = _Cell(value_65, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0)
        value_66 = _roots.keep(None)
        state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad = _Cell(value_66, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad)
        value_67 = _roots.keep(None)
        state.global_t2p_rt_core_ts_asciiCollation_179065____48800960f6 = _Cell(value_67, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asciiCollation_179065____48800960f6)
        value_68 = _roots.keep(None)
        state.global_t2p_rt_core_ts_uppercaseRows_187893____8ed1498a67 = _Cell(value_68, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_uppercaseRows_187893____8ed1498a67)
        value_69 = _roots.keep(None)
        state.global_t2p_rt_core_ts_lowercaseRows_187928____e331f0d905 = _Cell(value_69, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_lowercaseRows_187928____e331f0d905)
        value_70 = _roots.keep(None)
        state.global_t2p_rt_core_ts_casedRanges_187961____9963f86039 = _Cell(value_70, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_casedRanges_187961____9963f86039)
        value_71 = _roots.keep(None)
        state.global_t2p_rt_core_ts_ignorableRanges_187992____3e2efdabe1 = _Cell(value_71, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_ignorableRanges_187992____3e2efdabe1)
        value_72 = _roots.keep(None)
        state.global_t2p_rt_core_ts_joiningArrays_196648____59c4f90bef = _Cell(value_72, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_joiningArrays_196648____59c4f90bef)
        value_73 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_sortMinGallop_213870____632ec844d6 = _Cell(value_73, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_sortMinGallop_213870____632ec844d6)
        value_74 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_reflectGlobalCache_236818_5ae36c7f21 = _Cell(value_74, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_reflectGlobalCache_236818_5ae36c7f21)
        value_75 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_proxyGlobalCache_263128___d67386fb3c = _Cell(value_75, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_proxyGlobalCache_263128___d67386fb3c)
        value_76 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_restrictedFunctionThrower_397d872883 = _Cell(value_76, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_restrictedFunctionThrower_397d872883)
        value_77 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_jsObjectToStringMethod_26_5508a25d4e = _Cell(value_77, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_jsObjectToStringMethod_26_5508a25d4e)
        value_78 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_269693_done____f2a4ed174b = _Cell(value_78, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_269693_done____f2a4ed174b)
        value_79 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_269776_done____7f428c4ef0 = _Cell(value_79, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_269776_done____7f428c4ef0)
        value_80 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_269834_done____7799e6d7cc = _Cell(value_80, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_269834_done____7799e6d7cc)
        value_81 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_269963_done____0bea20a450 = _Cell(value_81, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_269963_done____0bea20a450)
        value_82 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270137_done____e8e8a01448 = _Cell(value_82, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270137_done____e8e8a01448)
        value_83 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270226_done____3f821ed578 = _Cell(value_83, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270226_done____3f821ed578)
        value_84 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270316_done____8b3b700f8d = _Cell(value_84, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270316_done____8b3b700f8d)
        value_85 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270419_done____c378a05548 = _Cell(value_85, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270419_done____c378a05548)
        value_86 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270525_done____b34464954f = _Cell(value_86, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270525_done____b34464954f)
        value_87 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270628_done____a94096172e = _Cell(value_87, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270628_done____a94096172e)
        value_88 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270743_done____09ac565076 = _Cell(value_88, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270743_done____09ac565076)
        value_89 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270827_done____a843459bbf = _Cell(value_89, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270827_done____a843459bbf)
        value_90 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270865_done____d3bca781c9 = _Cell(value_90, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270865_done____d3bca781c9)
        value_91 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_270917_done____238eb1f1b8 = _Cell(value_91, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_270917_done____238eb1f1b8)
        value_92 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271017_done____c070c3d1bc = _Cell(value_92, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271017_done____c070c3d1bc)
        value_93 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271060_done____36f7ab5483 = _Cell(value_93, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271060_done____36f7ab5483)
        value_94 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271101_done____ab1fe89b7e = _Cell(value_94, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271101_done____ab1fe89b7e)
        value_95 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271150_done____d0af699767 = _Cell(value_95, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271150_done____d0af699767)
        value_96 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271195_done____f5c11f2ce1 = _Cell(value_96, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271195_done____f5c11f2ce1)
        value_97 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271244_done____4b12c28d72 = _Cell(value_97, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271244_done____4b12c28d72)
        value_98 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271287_done____c1376a9dbe = _Cell(value_98, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271287_done____c1376a9dbe)
        value_99 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271338_done____3efb4af069 = _Cell(value_99, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271338_done____3efb4af069)
        value_100 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271379_done____06bf50a48b = _Cell(value_100, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271379_done____06bf50a48b)
        value_101 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271426_done____98e7460d29 = _Cell(value_101, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271426_done____98e7460d29)
        value_102 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271469_done____835644ce31 = _Cell(value_102, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271469_done____835644ce31)
        value_103 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271518_done____9aaaa3d0b0 = _Cell(value_103, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271518_done____9aaaa3d0b0)
        value_104 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271567_done____c2f46c641a = _Cell(value_104, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271567_done____c2f46c641a)
        value_105 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271610_done____9508877852 = _Cell(value_105, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271610_done____9508877852)
        value_106 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271655_done____d31b441ce2 = _Cell(value_106, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271655_done____d31b441ce2)
        value_107 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271698_done____8059f02238 = _Cell(value_107, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271698_done____8059f02238)
        value_108 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271751_done____f60f9a8790 = _Cell(value_108, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271751_done____f60f9a8790)
        value_109 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271802_done____467306fb4a = _Cell(value_109, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271802_done____467306fb4a)
        value_110 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271863_done____02840d16be = _Cell(value_110, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271863_done____02840d16be)
        value_111 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271920_done____d44df5db6e = _Cell(value_111, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271920_done____d44df5db6e)
        value_112 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271971_done____99fb3bc2b0 = _Cell(value_112, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271971_done____99fb3bc2b0)
        value_113 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272020_done____a55304669f = _Cell(value_113, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272020_done____a55304669f)
        value_114 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272065_done____8084431b39 = _Cell(value_114, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272065_done____8084431b39)
        value_115 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272112_done____4db882c6a1 = _Cell(value_115, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272112_done____4db882c6a1)
        value_116 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272159_done____f8c6a2f502 = _Cell(value_116, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272159_done____f8c6a2f502)
        value_117 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272206_done____fc1f739ce4 = _Cell(value_117, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272206_done____fc1f739ce4)
        value_118 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272303_done____664cffbfcf = _Cell(value_118, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272303_done____664cffbfcf)
        value_119 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272418_done____2488ccead3 = _Cell(value_119, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272418_done____2488ccead3)
        value_120 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272527_done____b592148fda = _Cell(value_120, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272527_done____b592148fda)
        value_121 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272576_done____8af0e8e56f = _Cell(value_121, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272576_done____8af0e8e56f)
        value_122 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272633_done____d4a188ae98 = _Cell(value_122, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272633_done____d4a188ae98)
        value_123 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272692_done____aba2d3cf8a = _Cell(value_123, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272692_done____aba2d3cf8a)
        value_124 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272733_done____289489ff47 = _Cell(value_124, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272733_done____289489ff47)
        value_125 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272784_done____07ac312e48 = _Cell(value_125, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272784_done____07ac312e48)
        value_126 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272843_done____99c4525a2a = _Cell(value_126, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272843_done____99c4525a2a)
        value_127 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272896_done____78c2679bd9 = _Cell(value_127, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272896_done____78c2679bd9)
        value_128 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272953_done____dbaef8028b = _Cell(value_128, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272953_done____dbaef8028b)
        value_129 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273006_done____5ff56a0a0c = _Cell(value_129, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273006_done____5ff56a0a0c)
        value_130 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273053_done____f5e5da75e4 = _Cell(value_130, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273053_done____f5e5da75e4)
        value_131 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273108_done____2ea6aabed6 = _Cell(value_131, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273108_done____2ea6aabed6)
        value_132 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273157_done____b3a1d6c521 = _Cell(value_132, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273157_done____b3a1d6c521)
        value_133 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273202_done____781e9245f2 = _Cell(value_133, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273202_done____781e9245f2)
        value_134 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273257_done____19fe375cf8 = _Cell(value_134, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273257_done____19fe375cf8)
        value_135 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273308_done____12204ab7dd = _Cell(value_135, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273308_done____12204ab7dd)
        value_136 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273362_done____5c21296407 = _Cell(value_136, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273362_done____5c21296407)
        value_137 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273415_done____f0b0fc65d7 = _Cell(value_137, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273415_done____f0b0fc65d7)
        value_138 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273468_done____11c1ffaf5d = _Cell(value_138, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273468_done____11c1ffaf5d)
        value_139 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273517_done____869606a291 = _Cell(value_139, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273517_done____869606a291)
        value_140 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273566_done____a4b0d7665a = _Cell(value_140, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273566_done____a4b0d7665a)
        value_141 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273615_done____ea84db71d6 = _Cell(value_141, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273615_done____ea84db71d6)
        value_142 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273662_done____c0d6c553e9 = _Cell(value_142, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273662_done____c0d6c553e9)
        value_143 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273713_done____c80f28ccbb = _Cell(value_143, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273713_done____c80f28ccbb)
        value_144 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273770_done____8c50bd1690 = _Cell(value_144, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273770_done____8c50bd1690)
        value_145 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273817_done____9503a5749b = _Cell(value_145, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273817_done____9503a5749b)
        value_146 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273870_done____8371763690 = _Cell(value_146, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273870_done____8371763690)
        value_147 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273919_done____624d68deff = _Cell(value_147, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273919_done____624d68deff)
        value_148 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273982_done____03c49a0499 = _Cell(value_148, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273982_done____03c49a0499)
        value_149 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274037_done____9fa1ffad25 = _Cell(value_149, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274037_done____9fa1ffad25)
        value_150 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274098_done____4fcdb2e7f8 = _Cell(value_150, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274098_done____4fcdb2e7f8)
        value_151 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274159_done____1fcb621831 = _Cell(value_151, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274159_done____1fcb621831)
        value_152 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274218_done____6f3c11a52f = _Cell(value_152, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274218_done____6f3c11a52f)
        value_153 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274277_done____1e35d26e0e = _Cell(value_153, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274277_done____1e35d26e0e)
        value_154 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274348_done____c91f5a7044 = _Cell(value_154, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274348_done____c91f5a7044)
        value_155 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274419_done____113475607f = _Cell(value_155, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274419_done____113475607f)
        value_156 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274472_done____725d624004 = _Cell(value_156, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274472_done____725d624004)
        value_157 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274524_done____7bc8f18299 = _Cell(value_157, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274524_done____7bc8f18299)
        value_158 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274575_done____02cc722e22 = _Cell(value_158, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274575_done____02cc722e22)
        value_159 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274784_done____005d264519 = _Cell(value_159, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274784_done____005d264519)
        value_160 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274864_done____c9f30b07c6 = _Cell(value_160, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274864_done____c9f30b07c6)
        value_161 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274942_done____bd6831fb85 = _Cell(value_161, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274942_done____bd6831fb85)
        value_162 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274959_done____9f6511b044 = _Cell(value_162, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274959_done____9f6511b044)
        value_163 = _roots.keep(None)
        state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_9cd92fac71 = _Cell(value_163, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_9cd92fac71)
        value_164 = _roots.keep(None)
        state.global_t2p_rt_core_ts_stringIteratorPrototype_2_d4b26789ac = _Cell(value_164, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stringIteratorPrototype_2_d4b26789ac)
        value_165 = _roots.keep(None)
        state.global_t2p_rt_core_ts_mapIteratorPrototype_2752_7ee16af5d3 = _Cell(value_165, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_mapIteratorPrototype_2752_7ee16af5d3)
        value_166 = _roots.keep(None)
        state.global_t2p_rt_core_ts_setIteratorPrototype_2753_d016cf415f = _Cell(value_166, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_setIteratorPrototype_2753_d016cf415f)
        value_167 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_weakMapClassCache_289419__6095bcc584 = _Cell(value_167, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakMapClassCache_289419__6095bcc584)
        value_168 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_weakSetClassCache_289474__38099d3bc5 = _Cell(value_168, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakSetClassCache_289474__38099d3bc5)
        value_169 = _roots.keep(None)
        state.global_t2p_rt_core_ts_weakRefTargets_292484____450381fb95 = _Cell(value_169, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakRefTargets_292484____450381fb95)
        value_170 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_weakRefClassCache_292555__6ef006ad0c = _Cell(value_170, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakRefClassCache_292555__6ef006ad0c)
        value_171 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmJobs_401368____ef7ccace94 = _Cell(value_171, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobs_401368____ef7ccace94)
        value_172 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c = _Cell(value_172, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c)
        value_173 = _roots.keep(False)
        state.global_t2p_rt_core_ts_realmJobsRunning_401419___86fedee060 = _Cell(value_173, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobsRunning_401419___86fedee060)
        value_174 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmJobFinalizers_401450_3ffee49fd7 = _Cell(value_174, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobFinalizers_401450_3ffee49fd7)
        value_175 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmEntryChecks_401489___6201dcfffa = _Cell(value_175, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmEntryChecks_401489___6201dcfffa)
        value_176 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmExit_401549____491f073863 = _Cell(value_176, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmExit_401549____491f073863)
        value_177 = _roots.keep(False)
        state.global_t2p_rt_core_ts_realmExitInstalled_401586_1d0271e149 = _Cell(value_177, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmExitInstalled_401586_1d0271e149)
        value_178 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmHostRun_401617____298aeb80c8 = _Cell(value_178, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmHostRun_401617____298aeb80c8)
        value_179 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmHostRelease_401693___6c0ebb75db = _Cell(value_179, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmHostRelease_401693___6c0ebb75db)
        value_180 = _roots.keep(False)
        state.global_t2p_rt_core_ts_realmHostInstalled_401737_c97eef706e = _Cell(value_180, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmHostInstalled_401737_c97eef706e)
        value_181 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405095_done____74f3ae45b3 = _Cell(value_181, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405095_done____74f3ae45b3)
        value_182 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405267_done____225ed7fa51 = _Cell(value_182, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405267_done____225ed7fa51)
        value_183 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405285_done____bfadfbfbad = _Cell(value_183, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405285_done____bfadfbfbad)
        value_184 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405302_done____0ebfdfc4e6 = _Cell(value_184, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405302_done____0ebfdfc4e6)
        value_185 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405365_done____33796ff563 = _Cell(value_185, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405365_done____33796ff563)
        value_186 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405432_done____28ad96aef0 = _Cell(value_186, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405432_done____28ad96aef0)
        value_187 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405469_done____ff99359564 = _Cell(value_187, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405469_done____ff99359564)
        value_188 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405530_done____b90af9aa00 = _Cell(value_188, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405530_done____b90af9aa00)
        value_189 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405593_done____9777c032e3 = _Cell(value_189, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405593_done____9777c032e3)
        value_190 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405657_done____2081fab518 = _Cell(value_190, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405657_done____2081fab518)
        value_191 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405719_done____c063090418 = _Cell(value_191, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405719_done____c063090418)
        value_192 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405838_done____68cac9608d = _Cell(value_192, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405838_done____68cac9608d)
        value_193 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405912_done____6fc5fe6b3a = _Cell(value_193, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405912_done____6fc5fe6b3a)
        value_194 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_405989_done____2dc3bdae6b = _Cell(value_194, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_405989_done____2dc3bdae6b)
        value_195 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_406050_done____db25a4a454 = _Cell(value_195, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_406050_done____db25a4a454)
        value_196 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_406089_done____c012df30a0 = _Cell(value_196, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_406089_done____c012df30a0)
        value_197 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c = _Cell(value_197, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c)
        value_198 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804 = _Cell(value_198, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804)
        value_199 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71 = _Cell(value_199, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71)
        value_200 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b = _Cell(value_200, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b)
        value_201 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71 = _Cell(value_201, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71)
        value_202 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_t2p_top_1652_done____6524aab229 = _Cell(value_202, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_t2p_top_1652_done____6524aab229)
        value_203 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_t2p_top_24917_done____d2beb3a27a = _Cell(value_203, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_t2p_top_24917_done____d2beb3a27a)
        value_204 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f = _Cell(value_204, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f)
        value_205 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3 = _Cell(value_205, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3)
        value_206 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc = _Cell(value_206, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc)
        value_207 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b = _Cell(value_207, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b)
        value_208 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e = _Cell(value_208, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e)
        value_209 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040 = _Cell(value_209, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040)
        value_210 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16 = _Cell(value_210, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16)
        value_211 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068 = _Cell(value_211, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068)
        value_212 = _roots.keep(None)
        state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47 = _Cell(value_212, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47)
        value_213 = _roots.keep(None)
        state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463 = _Cell(value_213, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463)
        value_214 = _roots.keep(None)
        state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2 = _Cell(value_214, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2)
        value_215 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2 = _Cell(value_215, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2)
        value_216 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f = _Cell(value_216, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f)
        value_217 = _roots.keep(None)
        state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f = _Cell(value_217, True)
        state._global_roots.append(state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f)
        value_218 = _roots.keep(False)
        state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2 = _Cell(value_218, True)
        state._global_roots.append(state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2)
        value_219 = _roots.keep(False)
        state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1 = _Cell(value_219, True)
        state._global_roots.append(state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1)
        value_220 = _roots.keep(0.0)
        state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47 = _Cell(value_220, True)
        state._global_roots.append(state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47)
        value_221 = _roots.keep(None)
        state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09 = _Cell(value_221, True)
        state._global_roots.append(state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09)
        value_222 = _roots.keep(None)
        state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109 = _Cell(value_222, True)
        state._global_roots.append(state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109)
        value_223 = _roots.keep(False)
        state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a = _Cell(value_223, True)
        state._global_roots.append(state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a)
        value_224 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_mapPrototype_883_4ec52a19a3 = _Cell(value_224, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_mapPrototype_883_4ec52a19a3)
        value_225 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_setPrototype_889_1d32948741 = _Cell(value_225, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_setPrototype_889_1d32948741)
        value_226 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_weakMapConstruct_47f60a2a99 = _Cell(value_226, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakMapConstruct_47f60a2a99)
        value_227 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_weakSetConstruct_7b92f80709 = _Cell(value_227, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakSetConstruct_7b92f80709)
        value_228 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_weakMapPrototype_25354244e0 = _Cell(value_228, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakMapPrototype_25354244e0)
        value_229 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_weakSetPrototype_77d1fd1dd4 = _Cell(value_229, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakSetPrototype_77d1fd1dd4)
        value_230 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_baseToString_916_a6c56ff90c = _Cell(value_230, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_baseToString_916_a6c56ff90c)
        value_231 = _roots.keep(False)
        state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72 = _Cell(value_231, True)
        state._global_roots.append(state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72)
        value_232 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1 = _Cell(value_232, True)
        state._global_roots.append(state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1)
        value_233 = _roots.keep('')
        state.global_t2p_rt_json_ts_hexDigits_10612____1579b10a8b = _Cell(value_233, True)
        state._global_roots.append(state.global_t2p_rt_json_ts_hexDigits_10612____1579b10a8b)
        value_234 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8 = _Cell(value_234, True)
        state._global_roots.append(state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8)
        value_235 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_uri_component_ts_binding_209____d633017feb = _Cell(value_235, True)
        state._global_roots.append(state.global_t2p_rt_uri_component_ts_binding_209____d633017feb)
        value_236 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad = _Cell(value_236, True)
        state._global_roots.append(state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad)
        value_237 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_regexp_ts_regExpGlobalCache_1712__3f2c4db982 = _Cell(value_237, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_regExpGlobalCache_1712__3f2c4db982)
        value_238 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6 = _Cell(value_238, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6)
        value_239 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_483d97931b = _Cell(value_239, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_483d97931b)
        value_240 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_1993_done____72a989db1e = _Cell(value_240, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_1993_done____72a989db1e)
        value_241 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_compiledSources_2061____f9c8ae2487 = _Cell(value_241, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_compiledSources_2061____f9c8ae2487)
        value_242 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_compiledPrograms_2099___5d3a2a52bf = _Cell(value_242, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_compiledPrograms_2099___5d3a2a52bf)
        value_243 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_compiledFlags_2144____84859af525 = _Cell(value_243, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_compiledFlags_2144____84859af525)
        value_244 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_caseAliases_2179____ac7f1b23b9 = _Cell(value_244, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_caseAliases_2179____ac7f1b23b9)
        value_245 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_regexp_ts_builtinExec_50486____71d01df8b7 = _Cell(value_245, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_builtinExec_50486____71d01df8b7)
        value_246 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_66293_done____3b8de0af26 = _Cell(value_246, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_66293_done____3b8de0af26)
        value_247 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_66356_done____1c4354280f = _Cell(value_247, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_66356_done____1c4354280f)
        value_248 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_66424_done____8f6aa9597e = _Cell(value_248, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_66424_done____8f6aa9597e)
        value_249 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_66523_done____0468036a94 = _Cell(value_249, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_66523_done____0468036a94)
        value_250 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_66634_done____b755f90bd2 = _Cell(value_250, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_66634_done____b755f90bd2)
        value_251 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_66755_done____4ee944cb63 = _Cell(value_251, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_66755_done____4ee944cb63)
        value_252 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_66873_done____6f9ab0d1cc = _Cell(value_252, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_66873_done____6f9ab0d1cc)
        value_253 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_67000_done____c1fa918eb8 = _Cell(value_253, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_67000_done____c1fa918eb8)
        value_254 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_67135_done____142404c4ec = _Cell(value_254, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_67135_done____142404c4ec)
        value_255 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_67268_done____01515bdc27 = _Cell(value_255, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_67268_done____01515bdc27)
        value_256 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_67395_done____d42a948120 = _Cell(value_256, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_67395_done____d42a948120)
        value_257 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_67524_done____a6ca91f8c7 = _Cell(value_257, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_67524_done____a6ca91f8c7)
        value_258 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_67652_done____8f098e5536 = _Cell(value_258, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_67652_done____8f098e5536)
        value_259 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_67787_done____2d4b90bda3 = _Cell(value_259, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_67787_done____2d4b90bda3)
        value_260 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_67925_done____f65314703e = _Cell(value_260, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_67925_done____f65314703e)
        value_261 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68040_done____89a8ad624e = _Cell(value_261, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68040_done____89a8ad624e)
        value_262 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68175_done____4ac6c3ff3a = _Cell(value_262, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68175_done____4ac6c3ff3a)
        value_263 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68314_done____72ce7c440b = _Cell(value_263, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68314_done____72ce7c440b)
        value_264 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68462_done____d38f325ed6 = _Cell(value_264, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68462_done____d38f325ed6)
        value_265 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68607_done____dcac03bf10 = _Cell(value_265, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68607_done____dcac03bf10)
        value_266 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68749_done____a4d6988c3a = _Cell(value_266, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68749_done____a4d6988c3a)
        value_267 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68888_done____9409b87a3f = _Cell(value_267, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68888_done____9409b87a3f)
        value_268 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68951_done____25eec1e335 = _Cell(value_268, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68951_done____25eec1e335)
        value_269 = _roots.keep(None)
        state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4 = _Cell(value_269, True)
        state._global_roots.append(state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4)
        value_270 = _roots.keep(None)
        state.global_t2p_rt_intl_date_time_format_ts_zones_11_b9cdc45813 = _Cell(value_270, True)
        state._global_roots.append(state.global_t2p_rt_intl_date_time_format_ts_zones_11_b9cdc45813)
        value_271 = _roots.keep(None)
        state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd = _Cell(value_271, True)
        state._global_roots.append(state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd)
        value_272 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_intl_date_time_format_ts_duration_14ee7a1ebc = _Cell(value_272, True)
        state._global_roots.append(state.global_t2p_rt_intl_date_time_format_ts_duration_14ee7a1ebc)
        value_273 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_intl_date_time_format_ts_classVal_11cc11f520 = _Cell(value_273, True)
        state._global_roots.append(state.global_t2p_rt_intl_date_time_format_ts_classVal_11cc11f520)
        value_274 = _roots.keep(None)
        state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be = _Cell(value_274, True)
        state._global_roots.append(state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be)
        value_275 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7 = _Cell(value_275, True)
        state._global_roots.append(state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7)
        value_276 = _roots.keep(None)
        state.global_t2p_rt_date_ts_weekdays_3846____948304dacc = _Cell(value_276, True)
        state._global_roots.append(state.global_t2p_rt_date_ts_weekdays_3846____948304dacc)
        value_277 = _roots.keep(None)
        state.global_t2p_rt_date_ts_months_3917____2c11a4df4e = _Cell(value_277, True)
        state._global_roots.append(state.global_t2p_rt_date_ts_months_3917____2c11a4df4e)
        value_278 = _roots.keep(None)
        state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b = _Cell(value_278, True)
        state._global_roots.append(state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b)
        value_279 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6 = _Cell(value_279, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6)
        value_280 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_ended_1667____6b6ad0e158 = _Cell(value_280, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_ended_1667____6b6ad0e158)
        value_281 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162 = _Cell(value_281, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162)
        value_282 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba = _Cell(value_282, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba)
        value_283 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86 = _Cell(value_283, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86)
        value_284 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02 = _Cell(value_284, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02)
        value_285 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8 = _Cell(value_285, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8)
        value_286 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6 = _Cell(value_286, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6)
        value_287 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61 = _Cell(value_287, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61)
        value_288 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5 = _Cell(value_288, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5)
        value_289 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_EXTEND_2188____0424650c33 = _Cell(value_289, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_EXTEND_2188____0424650c33)
        value_290 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3 = _Cell(value_290, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3)
        value_291 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87 = _Cell(value_291, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87)
        value_292 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c = _Cell(value_292, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c)
        value_293 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434 = _Cell(value_293, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434)
        value_294 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_PREPEND_2241____b6e7926486 = _Cell(value_294, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_PREPEND_2241____b6e7926486)
        value_295 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_SPACING_2251____d68a4b569d = _Cell(value_295, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_SPACING_2251____d68a4b569d)
        value_296 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983 = _Cell(value_296, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983)
        value_297 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800 = _Cell(value_297, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800)
        value_298 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1 = _Cell(value_298, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1)
        value_299 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf = _Cell(value_299, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf)
        value_300 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c = _Cell(value_300, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c)
        value_301 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488 = _Cell(value_301, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488)
        value_302 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994 = _Cell(value_302, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994)
        value_303 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b = _Cell(value_303, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b)
        value_304 = _roots.keep(None)
        state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597 = _Cell(value_304, True)
        state._global_roots.append(state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597)
        value_305 = _roots.keep(None)
        state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2 = _Cell(value_305, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2)
        value_306 = _roots.keep(None)
        state.global_t2p_rt_generator_ts_states_2169____fb8c907eca = _Cell(value_306, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_states_2169____fb8c907eca)
        value_307 = _roots.keep(None)
        state.global_t2p_rt_generator_ts_missingState_2241____a4f5444e10 = _Cell(value_307, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_missingState_2241____a4f5444e10)
        value_308 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c = _Cell(value_308, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c)
        value_309 = _roots.keep(None)
        state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e = _Cell(value_309, True)
        state._global_roots.append(state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e)
        value_310 = _roots.keep(None)
        state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484 = _Cell(value_310, True)
        state._global_roots.append(state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484)
        value_311 = _roots.keep(None)
        state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707 = _Cell(value_311, True)
        state._global_roots.append(state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707)
        value_312 = _roots.keep(None)
        state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3 = _Cell(value_312, True)
        state._global_roots.append(state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3)
        value_313 = _roots.keep(None)
        state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246 = _Cell(value_313, True)
        state._global_roots.append(state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246)
        value_314 = _roots.keep(_storage._zero_286a965f7ec2aa())
        state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6 = _Cell(value_314, True)
        state._global_roots.append(state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6)
        value_315 = _roots.keep(0)
        state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68 = _Cell(value_315, True)
        state._global_roots.append(state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68)
        value_316 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_unicodeProp_3f86dd3aba(state)
        _roots.operands[-1].append(value_316)
        state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1.value = value_316
        value_317 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_unicodeProp_691db270e8(state)
        _roots.operands[-1].append(value_317)
        state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98.value = value_317
        value_318 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_unicodeUppe_5c7b0d6ab6(state)
        state.global_t2p_rt_unicode_properties_ts_unicodeUppe_16bb16e18b.value = value_318
        value_319 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_unicodeLowe_984a4b5538(state)
        state.global_t2p_rt_unicode_properties_ts_unicodeLowe_a12578e6a9.value = value_319
        value_320 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_alphabet_376___in_c423f1a7e1(state)
        state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b.value = value_320
        value_321 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_minimum_430___ini_44cd00b911(state)
        state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c.value = value_321
        value_322 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_LIMB_589___initi_a376f66c64(state)
        state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.value = value_322
        value_323 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_POW2_608___initi_198255784f(state)
        _roots.operands[-1].append(value_323)
        state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.value = value_323
        value_324 = unit_978244ecfe9e.fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4(state)
        _roots.operands[-1].append(value_324)
        state.global_t2p_rt_core_ts_executionScope_2295____c13518979b.value = value_324
        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_325)
        state._heap.poll()
        state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = value_325
        value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
        _roots.operands[-1].append(value_326)
        state._heap.poll()
        state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.value = value_326
        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_327)
        state._heap.poll()
        state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.value = value_327
        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_328)
        state._heap.poll()
        state.global_t2p_rt_core_ts_typeErrorClassCache_14440_0a83c92411.value = value_328
        value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_329)
        state._heap.poll()
        state.global_t2p_rt_core_ts_rangeErrorClassCache_1449_19c7be5dd5.value = value_329
        value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_330)
        state._heap.poll()
        state.global_t2p_rt_core_ts_syntaxErrorClassCache_145_a626c02747.value = value_330
        value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_331)
        state._heap.poll()
        state.global_t2p_rt_core_ts_uriErrorClassCache_14614__942e8b29c3.value = value_331
        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_332)
        state._heap.poll()
        state.global_t2p_rt_core_ts_referenceErrorClassCache__64e0de78be.value = value_332
        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_333)
        state._heap.poll()
        state.global_t2p_rt_core_ts_mapClassCache_14732____3abbbecb2f.value = value_333
        value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_334)
        state._heap.poll()
        state.global_t2p_rt_core_ts_setClassCache_14783____eb0892889d.value = value_334
        value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_335)
        state._heap.poll()
        state.global_t2p_rt_core_ts_objectGlobalCache_14834___89f0078b22.value = value_335
        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_336)
        state._heap.poll()
        state.global_t2p_rt_core_ts_arrayGlobalCache_14889____51c139ad2b.value = value_336
        value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_337)
        state._heap.poll()
        state.global_t2p_rt_core_ts_mathGlobalCache_14943____146112f310.value = value_337
        value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_338)
        state._heap.poll()
        state.global_t2p_rt_core_ts_numberGlobalCache_14996___f202fdcc17.value = value_338
        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_339)
        state._heap.poll()
        state.global_t2p_rt_core_ts_stringGlobalCache_15051___4d2a06d934.value = value_339
        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_340)
        state._heap.poll()
        state.global_t2p_rt_core_ts_booleanGlobalCache_15106__a82e2fe21f.value = value_340
        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_341)
        state._heap.poll()
        state.global_t2p_rt_core_ts_parseIntCache_15162____146fa10710.value = value_341
        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_342)
        state._heap.poll()
        state.global_t2p_rt_core_ts_parseFloatCache_15213____51f5f0cc5c.value = value_342
        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_343)
        state._heap.poll()
        state.global_t2p_rt_core_ts_isNaNCache_15266____00028525a9.value = value_343
        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_344)
        state._heap.poll()
        state.global_t2p_rt_core_ts_isFiniteCache_15314____560dfe7454.value = value_344
        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_345)
        state._heap.poll()
        state.global_t2p_rt_core_ts_functionConstructorCache__959e064fbb.value = value_345
        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_346)
        state._heap.poll()
        state.global_t2p_rt_core_ts_asyncFunctionConstructorC_ecd617f17c.value = value_346
        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_347)
        state._heap.poll()
        state.global_t2p_rt_core_ts_generatorFunctionPrototyp_ac55277b23.value = value_347
        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_348)
        state._heap.poll()
        state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_a7215c193f.value = value_348
        value_349 = unit_8bbb157562b1.fn_t2p_rt_core_ts_nextSymbolHash_16208___in_dae9df0c92(state)
        state.global_t2p_rt_core_ts_nextSymbolHash_16208____c69aeb4573.value = value_349
        value_350 = unit_73e301235121.fn_t2p_rt_core_ts_objectPrototype_16240___i_4d2c3d680e(state)
        _roots.operands[-1].append(value_350)
        state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.value = value_350
        value_351 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_enumerationNumberPrototyp_767d3a0b18(state)
        _roots.operands[-1].append(value_351)
        state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed.value = value_351
        value_352 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_enumerationBooleanPrototy_05c09643bc(state)
        _roots.operands[-1].append(value_352)
        state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23.value = value_352
        value_353 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_indexedCollections_27959__26388ecf69(state)
        _roots.operands[-1].append(value_353)
        state.global_t2p_rt_core_ts_indexedCollections_27959__587770f557.value = value_353
        value_354 = unit_73e301235121.fn_t2p_rt_core_ts_jsTypedArrayNames_52972___1f308dc8fa(state)
        _roots.operands[-1].append(value_354)
        state.global_t2p_rt_core_ts_jsTypedArrayNames_52972___b9a4e58b08.value = value_354
        value_355 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayPrototype_64160___in_63f9483756(state)
        _roots.operands[-1].append(value_355)
        state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.value = value_355
        value_356 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_functionPrototype_66180___c6cf275273(state)
        _roots.operands[-1].append(value_356)
        state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.value = value_356
        value_357 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_asyncFunctionPrototype_66_98ab91c4fc(state)
        _roots.operands[-1].append(value_357)
        state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_f51472aedd.value = value_357
        value_358 = unit_8bbb157562b1.fn_t2p_rt_core_ts_iteratorPrototype_66758___6a42e7c288(state)
        _roots.operands[-1].append(value_358)
        state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b.value = value_358
        value_359 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_moduleFunctionNames_71079_dcd484c1ab(state)
        _roots.operands[-1].append(value_359)
        state.global_t2p_rt_core_ts_moduleFunctionNames_71079_df33442aa7.value = value_359
        value_360 = unit_51fda80c043a.fn_t2p_rt_core_ts_moduleFunctionValues_7114_9ec7a3d195(state)
        _roots.operands[-1].append(value_360)
        state.global_t2p_rt_core_ts_moduleFunctionValues_7114_5116781937.value = value_360
        value_361 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_compiledFunctionBodies_74_de78ed113d(state)
        _roots.operands[-1].append(value_361)
        state.global_t2p_rt_core_ts_compiledFunctionBodies_74_f67bc98bb8.value = value_361
        value_362 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_scopeCompiler_76303___ini_5915282963(state)
        _roots.operands[-1].append(value_362)
        state.global_t2p_rt_core_ts_scopeCompiler_76303____52087af8c7.value = value_362
        value_363 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_nativeAllocators_83418____9bca516b3c(state)
        _roots.operands[-1].append(value_363)
        state.global_t2p_rt_core_ts_nativeAllocators_83418____57a834d471.value = value_363
        value_364 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sourceDerivedClasses_8599_dbb0220076(state)
        _roots.operands[-1].append(value_364)
        state.global_t2p_rt_core_ts_sourceDerivedClasses_8599_6415206a74.value = value_364
        value_365 = unit_978244ecfe9e.fn_t2p_rt_core_ts_errorPrototype_103579___i_f01603ef72(state)
        _roots.operands[-1].append(value_365)
        state.global_t2p_rt_core_ts_errorPrototype_103579____3349e0a73e.value = value_365
        value_366 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_sourceCallFrames_105143___8317705364(state)
        _roots.operands[-1].append(value_366)
        state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.value = value_366
        value_367 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_errorStacks_105293___init_6462c00322(state)
        _roots.operands[-1].append(value_367)
        state.global_t2p_rt_core_ts_errorStacks_105293____0c4141415e.value = value_367
        value_368 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_absentStack_105361___init_c40984f330(state)
        _roots.operands[-1].append(value_368)
        state.global_t2p_rt_core_ts_absentStack_105361____64a90f4f68.value = value_368
        value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_369)
        state._heap.poll()
        state.global_t2p_rt_core_ts_stackGetter_106710____221d7eb169.value = value_369
        value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_370)
        state._heap.poll()
        state.global_t2p_rt_core_ts_stackSetter_106759____7e5aa9d76a.value = value_370
        value_371 = unit_978244ecfe9e.fn_t2p_rt_core_ts_suppressedErrorConstructo_dcdd323f9e(state)
        _roots.operands[-1].append(value_371)
        state.global_t2p_rt_core_ts_suppressedErrorConstructo_0ac208c414.value = value_371
        value_372 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolRegistry_115515___i_b04891a7ba(state)
        _roots.operands[-1].append(value_372)
        state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d.value = value_372
        value_373 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_wellKnownSymbols_115564___b1a08c2205(state)
        _roots.operands[-1].append(value_373)
        state.global_t2p_rt_core_ts_wellKnownSymbols_115564___43dfbfdcf3.value = value_373
        value_374 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_symbolPrototype_115615____1e33c292ba(state)
        _roots.operands[-1].append(value_374)
        state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.value = value_374
        value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_375)
        state._heap.poll()
        state.global_t2p_rt_core_ts_symbolGlobalCache_115711__5b5030eeb6.value = value_375
        value_376 = unit_232313f05355.fn_t2p_rt_core_ts_bigintPrototype_138411____0af415eb79(state)
        _roots.operands[-1].append(value_376)
        state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea.value = value_376
        value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_377)
        state._heap.poll()
        state.global_t2p_rt_core_ts_bigintGlobalCache_138519__bfbdbba817.value = value_377
        value_378 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_BIGINT_MAX_BITS_148209____10097c328e(state)
        state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148209____4002a2da9f.value = value_378
        value_379 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__bdd145c9ed(state)
        state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__7c4d909b0f.value = value_379
        value_380 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringPrototype_157935____fbfb5165b9(state)
        _roots.operands[-1].append(value_380)
        state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.value = value_380
        value_381 = unit_232313f05355.fn_t2p_rt_core_ts_regExpHooks_162979___init_02d6906187(state)
        _roots.operands[-1].append(value_381)
        state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.value = value_381
        value_382 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_asciiCollation_179065___i_e95dd330a5(state)
        _roots.operands[-1].append(value_382)
        state.global_t2p_rt_core_ts_asciiCollation_179065____48800960f6.value = value_382
        value_383 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_uppercaseRows_187893___in_a15b7306f1(state)
        _roots.operands[-1].append(value_383)
        state.global_t2p_rt_core_ts_uppercaseRows_187893____8ed1498a67.value = value_383
        value_384 = unit_eb829ee37b31.fn_t2p_rt_core_ts_lowercaseRows_187928___in_2cb1ff40c9(state)
        _roots.operands[-1].append(value_384)
        state.global_t2p_rt_core_ts_lowercaseRows_187928____e331f0d905.value = value_384
        value_385 = unit_eb829ee37b31.fn_t2p_rt_core_ts_casedRanges_187961___init_33e9282cc9(state)
        _roots.operands[-1].append(value_385)
        state.global_t2p_rt_core_ts_casedRanges_187961____9963f86039.value = value_385
        value_386 = unit_de618a50001c.fn_t2p_rt_core_ts_ignorableRanges_187992____faf6bc25b7(state)
        _roots.operands[-1].append(value_386)
        state.global_t2p_rt_core_ts_ignorableRanges_187992____3e2efdabe1.value = value_386
        value_387 = unit_51fda80c043a.fn_t2p_rt_core_ts_joiningArrays_196648___in_5064dc75a7(state)
        _roots.operands[-1].append(value_387)
        state.global_t2p_rt_core_ts_joiningArrays_196648____59c4f90bef.value = value_387
        value_388 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortMinGallop_213870___in_8a9372d0f3(state)
        state.global_t2p_rt_core_ts_sortMinGallop_213870____632ec844d6.value = value_388
        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_389)
        state._heap.poll()
        state.global_t2p_rt_core_ts_reflectGlobalCache_236818_5ae36c7f21.value = value_389
        value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_390)
        state._heap.poll()
        state.global_t2p_rt_core_ts_proxyGlobalCache_263128___d67386fb3c.value = value_390
        value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_391)
        state._heap.poll()
        state.global_t2p_rt_core_ts_restrictedFunctionThrower_397d872883.value = value_391
        value_392 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectToStringMethod_26_8529332dbe(state)
        _roots.operands[-1].append(value_392)
        state.global_t2p_rt_core_ts_jsObjectToStringMethod_26_5508a25d4e.value = value_392
        value_393 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_269693_done___ini_fa2a267f7d(state)
        state.global_t2p_rt_core_ts_t2p_top_269693_done____f2a4ed174b.value = value_393
        value_394 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_269776_done___ini_b4c72ff0ea(state)
        state.global_t2p_rt_core_ts_t2p_top_269776_done____7f428c4ef0.value = value_394
        value_395 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_269834_done___ini_f2b9543101(state)
        state.global_t2p_rt_core_ts_t2p_top_269834_done____7799e6d7cc.value = value_395
        value_396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_269963_done___ini_760350914b(state)
        state.global_t2p_rt_core_ts_t2p_top_269963_done____0bea20a450.value = value_396
        value_397 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_270137_done___ini_0b8f6b6f1d(state)
        state.global_t2p_rt_core_ts_t2p_top_270137_done____e8e8a01448.value = value_397
        value_398 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_270226_done___ini_46af50c620(state)
        state.global_t2p_rt_core_ts_t2p_top_270226_done____3f821ed578.value = value_398
        value_399 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_270316_done___ini_c3b6c3ae35(state)
        state.global_t2p_rt_core_ts_t2p_top_270316_done____8b3b700f8d.value = value_399
        value_400 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_270419_done___ini_96fbff32c2(state)
        state.global_t2p_rt_core_ts_t2p_top_270419_done____c378a05548.value = value_400
        value_401 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_270525_done___ini_354316a069(state)
        state.global_t2p_rt_core_ts_t2p_top_270525_done____b34464954f.value = value_401
        value_402 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_270628_done___ini_1fed0ada39(state)
        state.global_t2p_rt_core_ts_t2p_top_270628_done____a94096172e.value = value_402
        value_403 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_270743_done___ini_d8b28a214a(state)
        state.global_t2p_rt_core_ts_t2p_top_270743_done____09ac565076.value = value_403
        value_404 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_270827_done___ini_220d514cde(state)
        state.global_t2p_rt_core_ts_t2p_top_270827_done____a843459bbf.value = value_404
        value_405 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_270865_done___ini_164aa8ad62(state)
        state.global_t2p_rt_core_ts_t2p_top_270865_done____d3bca781c9.value = value_405
        value_406 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_270917_done___ini_5929649760(state)
        state.global_t2p_rt_core_ts_t2p_top_270917_done____238eb1f1b8.value = value_406
        value_407 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_271017_done___ini_621f986bef(state)
        state.global_t2p_rt_core_ts_t2p_top_271017_done____c070c3d1bc.value = value_407
        value_408 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_271060_done___ini_67a672b013(state)
        state.global_t2p_rt_core_ts_t2p_top_271060_done____36f7ab5483.value = value_408
        value_409 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_271101_done___ini_11e4b0339b(state)
        state.global_t2p_rt_core_ts_t2p_top_271101_done____ab1fe89b7e.value = value_409
        value_410 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_271150_done___ini_3aade2b820(state)
        state.global_t2p_rt_core_ts_t2p_top_271150_done____d0af699767.value = value_410
        value_411 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_271195_done___ini_665f1265ed(state)
        state.global_t2p_rt_core_ts_t2p_top_271195_done____f5c11f2ce1.value = value_411
        value_412 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_271244_done___ini_8753339449(state)
        state.global_t2p_rt_core_ts_t2p_top_271244_done____4b12c28d72.value = value_412
        value_413 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_271287_done___ini_1b3ed52a09(state)
        state.global_t2p_rt_core_ts_t2p_top_271287_done____c1376a9dbe.value = value_413
        value_414 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_271338_done___ini_977616c126(state)
        state.global_t2p_rt_core_ts_t2p_top_271338_done____3efb4af069.value = value_414
        value_415 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_271379_done___ini_632ed5f171(state)
        state.global_t2p_rt_core_ts_t2p_top_271379_done____06bf50a48b.value = value_415
        value_416 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_271426_done___ini_790db50769(state)
        state.global_t2p_rt_core_ts_t2p_top_271426_done____98e7460d29.value = value_416
        value_417 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_271469_done___ini_5bac44f6ba(state)
        state.global_t2p_rt_core_ts_t2p_top_271469_done____835644ce31.value = value_417
        value_418 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_271518_done___ini_95455d5d25(state)
        state.global_t2p_rt_core_ts_t2p_top_271518_done____9aaaa3d0b0.value = value_418
        value_419 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_271567_done___ini_2c7660b45e(state)
        state.global_t2p_rt_core_ts_t2p_top_271567_done____c2f46c641a.value = value_419
        value_420 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_271610_done___ini_e9cf7695c5(state)
        state.global_t2p_rt_core_ts_t2p_top_271610_done____9508877852.value = value_420
        value_421 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_271655_done___ini_b275c37729(state)
        state.global_t2p_rt_core_ts_t2p_top_271655_done____d31b441ce2.value = value_421
        value_422 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_271698_done___ini_064c639ff9(state)
        state.global_t2p_rt_core_ts_t2p_top_271698_done____8059f02238.value = value_422
        value_423 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_271751_done___ini_061f85dade(state)
        state.global_t2p_rt_core_ts_t2p_top_271751_done____f60f9a8790.value = value_423
        value_424 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_271802_done___ini_d0052e42dc(state)
        state.global_t2p_rt_core_ts_t2p_top_271802_done____467306fb4a.value = value_424
        value_425 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_271863_done___ini_2c911d4c31(state)
        state.global_t2p_rt_core_ts_t2p_top_271863_done____02840d16be.value = value_425
        value_426 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_271920_done___ini_a169c839c0(state)
        state.global_t2p_rt_core_ts_t2p_top_271920_done____d44df5db6e.value = value_426
        value_427 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874(state)
        state.global_t2p_rt_core_ts_t2p_top_271971_done____99fb3bc2b0.value = value_427
        value_428 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_272020_done___ini_730095db8c(state)
        state.global_t2p_rt_core_ts_t2p_top_272020_done____a55304669f.value = value_428
        value_429 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_272065_done___ini_8df922b955(state)
        state.global_t2p_rt_core_ts_t2p_top_272065_done____8084431b39.value = value_429
        value_430 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_272112_done___ini_862601acdb(state)
        state.global_t2p_rt_core_ts_t2p_top_272112_done____4db882c6a1.value = value_430
        value_431 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_272159_done___ini_3470f7d52e(state)
        state.global_t2p_rt_core_ts_t2p_top_272159_done____f8c6a2f502.value = value_431
        value_432 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_272206_done___ini_f820ce2e41(state)
        state.global_t2p_rt_core_ts_t2p_top_272206_done____fc1f739ce4.value = value_432
        value_433 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_272303_done___ini_44bbb561a3(state)
        state.global_t2p_rt_core_ts_t2p_top_272303_done____664cffbfcf.value = value_433
        value_434 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_272418_done___ini_d24ebc9da9(state)
        state.global_t2p_rt_core_ts_t2p_top_272418_done____2488ccead3.value = value_434
        value_435 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_272527_done___ini_c6b60817fe(state)
        state.global_t2p_rt_core_ts_t2p_top_272527_done____b592148fda.value = value_435
        value_436 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_272576_done___ini_398873d43f(state)
        state.global_t2p_rt_core_ts_t2p_top_272576_done____8af0e8e56f.value = value_436
        value_437 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_272633_done___ini_0b334e24da(state)
        state.global_t2p_rt_core_ts_t2p_top_272633_done____d4a188ae98.value = value_437
        value_438 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_272692_done___ini_25064a8bb6(state)
        state.global_t2p_rt_core_ts_t2p_top_272692_done____aba2d3cf8a.value = value_438
        value_439 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_272733_done___ini_aef80abecb(state)
        state.global_t2p_rt_core_ts_t2p_top_272733_done____289489ff47.value = value_439
        value_440 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_272784_done___ini_6c438bf607(state)
        state.global_t2p_rt_core_ts_t2p_top_272784_done____07ac312e48.value = value_440
        value_441 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_272843_done___ini_cc904baafb(state)
        state.global_t2p_rt_core_ts_t2p_top_272843_done____99c4525a2a.value = value_441
        value_442 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_272896_done___ini_a11dd474df(state)
        state.global_t2p_rt_core_ts_t2p_top_272896_done____78c2679bd9.value = value_442
        value_443 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_272953_done___ini_b229b4c31d(state)
        state.global_t2p_rt_core_ts_t2p_top_272953_done____dbaef8028b.value = value_443
        value_444 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273006_done___ini_88bf3d9cf5(state)
        state.global_t2p_rt_core_ts_t2p_top_273006_done____5ff56a0a0c.value = value_444
        value_445 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273053_done___ini_100bb08aaf(state)
        state.global_t2p_rt_core_ts_t2p_top_273053_done____f5e5da75e4.value = value_445
        value_446 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273108_done___ini_ac691cd16b(state)
        state.global_t2p_rt_core_ts_t2p_top_273108_done____2ea6aabed6.value = value_446
        value_447 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_273157_done___ini_f2ff6ef31c(state)
        state.global_t2p_rt_core_ts_t2p_top_273157_done____b3a1d6c521.value = value_447
        value_448 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273202_done___ini_290488f2f6(state)
        state.global_t2p_rt_core_ts_t2p_top_273202_done____781e9245f2.value = value_448
        value_449 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_273257_done___ini_9f0fd6107f(state)
        state.global_t2p_rt_core_ts_t2p_top_273257_done____19fe375cf8.value = value_449
        value_450 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_273308_done___ini_55c5bd2b20(state)
        state.global_t2p_rt_core_ts_t2p_top_273308_done____12204ab7dd.value = value_450
        value_451 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_273362_done___ini_1819a4b00e(state)
        state.global_t2p_rt_core_ts_t2p_top_273362_done____5c21296407.value = value_451
        value_452 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984(state)
        state.global_t2p_rt_core_ts_t2p_top_273415_done____f0b0fc65d7.value = value_452
        value_453 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_273468_done___ini_ff652db699(state)
        state.global_t2p_rt_core_ts_t2p_top_273468_done____11c1ffaf5d.value = value_453
        value_454 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_273517_done___ini_66a6297251(state)
        state.global_t2p_rt_core_ts_t2p_top_273517_done____869606a291.value = value_454
        value_455 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_273566_done___ini_e9b8a02fd6(state)
        state.global_t2p_rt_core_ts_t2p_top_273566_done____a4b0d7665a.value = value_455
        value_456 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_273615_done___ini_406050b187(state)
        state.global_t2p_rt_core_ts_t2p_top_273615_done____ea84db71d6.value = value_456
        value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_273662_done___ini_a4bf8f5b24(state)
        state.global_t2p_rt_core_ts_t2p_top_273662_done____c0d6c553e9.value = value_457
        value_458 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_273713_done___ini_e72058a6f8(state)
        state.global_t2p_rt_core_ts_t2p_top_273713_done____c80f28ccbb.value = value_458
        value_459 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273770_done___ini_cef28719b0(state)
        state.global_t2p_rt_core_ts_t2p_top_273770_done____8c50bd1690.value = value_459
        value_460 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_273817_done___ini_761597f101(state)
        state.global_t2p_rt_core_ts_t2p_top_273817_done____9503a5749b.value = value_460
        value_461 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273870_done___ini_3607da3596(state)
        state.global_t2p_rt_core_ts_t2p_top_273870_done____8371763690.value = value_461
        value_462 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_273919_done___ini_31566f677b(state)
        state.global_t2p_rt_core_ts_t2p_top_273919_done____624d68deff.value = value_462
        value_463 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_273982_done___ini_daffb51ce5(state)
        state.global_t2p_rt_core_ts_t2p_top_273982_done____03c49a0499.value = value_463
        value_464 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_274037_done___ini_09e34a5deb(state)
        state.global_t2p_rt_core_ts_t2p_top_274037_done____9fa1ffad25.value = value_464
        value_465 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_274098_done___ini_369dc91acb(state)
        state.global_t2p_rt_core_ts_t2p_top_274098_done____4fcdb2e7f8.value = value_465
        value_466 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_274159_done___ini_47050b2e2f(state)
        state.global_t2p_rt_core_ts_t2p_top_274159_done____1fcb621831.value = value_466
        value_467 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_274218_done___ini_f7d90ec9b1(state)
        state.global_t2p_rt_core_ts_t2p_top_274218_done____6f3c11a52f.value = value_467
        value_468 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_274277_done___ini_7265eac2c8(state)
        state.global_t2p_rt_core_ts_t2p_top_274277_done____1e35d26e0e.value = value_468
        value_469 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_274348_done___ini_522a9c4947(state)
        state.global_t2p_rt_core_ts_t2p_top_274348_done____c91f5a7044.value = value_469
        value_470 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_274419_done___ini_dea45e5b11(state)
        state.global_t2p_rt_core_ts_t2p_top_274419_done____113475607f.value = value_470
        value_471 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_274472_done___ini_7e2937d55c(state)
        state.global_t2p_rt_core_ts_t2p_top_274472_done____725d624004.value = value_471
        value_472 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_274524_done___ini_3f66d4c69d(state)
        state.global_t2p_rt_core_ts_t2p_top_274524_done____7bc8f18299.value = value_472
        value_473 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274575_done___ini_3408f58cc4(state)
        state.global_t2p_rt_core_ts_t2p_top_274575_done____02cc722e22.value = value_473
        value_474 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_274784_done___ini_db62398fee(state)
        state.global_t2p_rt_core_ts_t2p_top_274784_done____005d264519.value = value_474
        value_475 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_274864_done___ini_ed417705fa(state)
        state.global_t2p_rt_core_ts_t2p_top_274864_done____c9f30b07c6.value = value_475
        value_476 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_274942_done___ini_32949b1155(state)
        state.global_t2p_rt_core_ts_t2p_top_274942_done____bd6831fb85.value = value_476
        value_477 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_274959_done___ini_ddcff6962c(state)
        state.global_t2p_rt_core_ts_t2p_top_274959_done____9f6511b044.value = value_477
        value_478 = unit_73e301235121.fn_t2p_rt_core_ts_arrayIteratorPrototype_27_3afce1148b(state)
        _roots.operands[-1].append(value_478)
        state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_9cd92fac71.value = value_478
        value_479 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringIteratorPrototype_2_2920e0c03f(state)
        _roots.operands[-1].append(value_479)
        state.global_t2p_rt_core_ts_stringIteratorPrototype_2_d4b26789ac.value = value_479
        value_480 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapIteratorPrototype_2752_f4d1d02a7c(state)
        _roots.operands[-1].append(value_480)
        state.global_t2p_rt_core_ts_mapIteratorPrototype_2752_7ee16af5d3.value = value_480
        value_481 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_setIteratorPrototype_2753_a611db6391(state)
        _roots.operands[-1].append(value_481)
        state.global_t2p_rt_core_ts_setIteratorPrototype_2753_d016cf415f.value = value_481
        value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_482)
        state._heap.poll()
        state.global_t2p_rt_core_ts_weakMapClassCache_289419__6095bcc584.value = value_482
        value_483 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_483)
        state._heap.poll()
        state.global_t2p_rt_core_ts_weakSetClassCache_289474__38099d3bc5.value = value_483
        value_484 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_weakRefTargets_292484___i_0397d5e262(state)
        _roots.operands[-1].append(value_484)
        state.global_t2p_rt_core_ts_weakRefTargets_292484____450381fb95.value = value_484
        value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_485)
        state._heap.poll()
        state.global_t2p_rt_core_ts_weakRefClassCache_292555__6ef006ad0c.value = value_485
        value_486 = unit_8bbb157562b1.fn_t2p_rt_core_ts_realmJobs_401368___initia_5f2a3b3abe(state)
        _roots.operands[-1].append(value_486)
        state.global_t2p_rt_core_ts_realmJobs_401368____ef7ccace94.value = value_486
        value_487 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_realmJobCursor_401396___i_b52b5d7803(state)
        state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c.value = value_487
        value_488 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_realmJobsRunning_401419___e5b97b465f(state)
        state.global_t2p_rt_core_ts_realmJobsRunning_401419___86fedee060.value = value_488
        value_489 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_realmJobFinalizers_401450_08d3e841d8(state)
        _roots.operands[-1].append(value_489)
        state.global_t2p_rt_core_ts_realmJobFinalizers_401450_3ffee49fd7.value = value_489
        value_490 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_realmEntryChecks_401489___9716448e06(state)
        _roots.operands[-1].append(value_490)
        state.global_t2p_rt_core_ts_realmEntryChecks_401489___6201dcfffa.value = value_490
        value_491 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_realmExit_401549___initia_271844cf54(state)
        _roots.operands[-1].append(value_491)
        state.global_t2p_rt_core_ts_realmExit_401549____491f073863.value = value_491
        value_492 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_realmExitInstalled_401586_a8500795b8(state)
        state.global_t2p_rt_core_ts_realmExitInstalled_401586_1d0271e149.value = value_492
        value_493 = unit_73e301235121.fn_t2p_rt_core_ts_realmHostRun_401617___ini_b619e0aabf(state)
        _roots.operands[-1].append(value_493)
        state.global_t2p_rt_core_ts_realmHostRun_401617____298aeb80c8.value = value_493
        value_494 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_realmHostRelease_401693___17840e56f5(state)
        _roots.operands[-1].append(value_494)
        state.global_t2p_rt_core_ts_realmHostRelease_401693___6c0ebb75db.value = value_494
        value_495 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_realmHostInstalled_401737_e88180fe24(state)
        state.global_t2p_rt_core_ts_realmHostInstalled_401737_c97eef706e.value = value_495
        value_496 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_405095_done___ini_8e8f65e575(state)
        state.global_t2p_rt_core_ts_t2p_top_405095_done____74f3ae45b3.value = value_496
        value_497 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_405267_done___ini_5654ec263a(state)
        state.global_t2p_rt_core_ts_t2p_top_405267_done____225ed7fa51.value = value_497
        value_498 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_405285_done___ini_d00d9f0f5d(state)
        state.global_t2p_rt_core_ts_t2p_top_405285_done____bfadfbfbad.value = value_498
        value_499 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_405302_done___ini_8144e653b2(state)
        state.global_t2p_rt_core_ts_t2p_top_405302_done____0ebfdfc4e6.value = value_499
        value_500 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_405365_done___ini_1354a0c715(state)
        state.global_t2p_rt_core_ts_t2p_top_405365_done____33796ff563.value = value_500
        value_501 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_405432_done___ini_e55586cbdd(state)
        state.global_t2p_rt_core_ts_t2p_top_405432_done____28ad96aef0.value = value_501
        value_502 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_405469_done___ini_abe8643c46(state)
        state.global_t2p_rt_core_ts_t2p_top_405469_done____ff99359564.value = value_502
        value_503 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_405530_done___ini_7e8475d9ab(state)
        state.global_t2p_rt_core_ts_t2p_top_405530_done____b90af9aa00.value = value_503
        value_504 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_405593_done___ini_c216665e92(state)
        state.global_t2p_rt_core_ts_t2p_top_405593_done____9777c032e3.value = value_504
        value_505 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_405657_done___ini_8d25f42fe1(state)
        state.global_t2p_rt_core_ts_t2p_top_405657_done____2081fab518.value = value_505
        value_506 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_405719_done___ini_f0c5f2e5f7(state)
        state.global_t2p_rt_core_ts_t2p_top_405719_done____c063090418.value = value_506
        value_507 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_405838_done___ini_4f0ca95c63(state)
        state.global_t2p_rt_core_ts_t2p_top_405838_done____68cac9608d.value = value_507
        value_508 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_405912_done___ini_9610c07c43(state)
        state.global_t2p_rt_core_ts_t2p_top_405912_done____6fc5fe6b3a.value = value_508
        value_509 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_405989_done___ini_1ef26b9f34(state)
        state.global_t2p_rt_core_ts_t2p_top_405989_done____2dc3bdae6b.value = value_509
        value_510 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_406050_done___ini_e9c274c226(state)
        state.global_t2p_rt_core_ts_t2p_top_406050_done____db25a4a454.value = value_510
        value_511 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_406089_done___ini_c0244fd5fd(state)
        state.global_t2p_rt_core_ts_t2p_top_406089_done____c012df30a0.value = value_511
        value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_512)
        state._heap.poll()
        state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.value = value_512
        value_513 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_hostPromiseProperties__c6b8fe36ab(state)
        _roots.operands[-1].append(value_513)
        state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804.value = value_513
        value_514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_514)
        state._heap.poll()
        state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71.value = value_514
        value_515 = unit_8a73b480b428.fn_t2p_rt_promise_ts_rejectedPromises_1518__a10259fbe0(state)
        _roots.operands[-1].append(value_515)
        state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.value = value_515
        value_516 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_promisePrototype_1557__fc2f6d6cb0(state)
        _roots.operands[-1].append(value_516)
        state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.value = value_516
        value_517 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_t2p_top_1652_done___in_d7177353cb(state)
        state.global_t2p_rt_promise_ts_t2p_top_1652_done____6524aab229.value = value_517
        value_518 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150(state)
        state.global_t2p_rt_promise_ts_t2p_top_24917_done____d2beb3a27a.value = value_518
        value_519 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_SUSPENDED_STAR_a9dbcb2342(state)
        state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.value = value_519
        value_520 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_SUSPENDED_YIEL_d9701015cf(state)
        state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3.value = value_520
        value_521 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_EXECUTING_1260_6087557f2f(state)
        state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc.value = value_521
        value_522 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_DRAINING_1275__73c1b65f0c(state)
        state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b.value = value_522
        value_523 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_COMPLETED_1289_5433d77b4e(state)
        state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.value = value_523
        value_524 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_NORMAL_1350____1b9acdfdcd(state)
        state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.value = value_524
        value_525 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_RETURN_1362____d1dd8e5f5f(state)
        state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.value = value_525
        value_526 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_THROW_1374___i_a2f8981b78(state)
        state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.value = value_526
        value_527 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_byObject_2345__9fb461842a(state)
        _roots.operands[-1].append(value_527)
        state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47.value = value_527
        value_528 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_byFrame_2424___2c98f43039(state)
        _roots.operands[-1].append(value_528)
        state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463.value = value_528
        value_529 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_missingState_2_37fef38a18(state)
        _roots.operands[-1].append(value_529)
        state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2.value = value_529
        value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_530)
        state._heap.poll()
        state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.value = value_530
        value_531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_531)
        state._heap.poll()
        state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.value = value_531
        value_532 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_environmentChange_3e7a538461(state)
        _roots.operands[-1].append(value_532)
        state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.value = value_532
        value_533 = unit_fa6768f26563.fn_t2p_rt_module_ts_evaluating_1539___initi_921eece31b(state)
        state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = value_533
        value_534 = unit_fa6768f26563.fn_t2p_rt_module_ts_entrySelected_1560___in_de95dd3223(state)
        state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1.value = value_534
        value_535 = unit_fa6768f26563.fn_t2p_rt_module_ts_nextAsyncOrder_1584___i_7a70e4396d(state)
        state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47.value = value_535
        value_536 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_sources_2224____c078b024db(state)
        _roots.operands[-1].append(value_536)
        state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09.value = value_536
        value_537 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_sourceIndexes_2_41cab91afd(state)
        _roots.operands[-1].append(value_537)
        state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109.value = value_537
        value_538 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_linking_2315____2300d526ca(state)
        state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a.value = value_538
        value_539 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_mapPrototype_883_297aa1984b(state)
        _roots.operands[-1].append(value_539)
        state.global_t2p_rt_message_clone_ts_mapPrototype_883_4ec52a19a3.value = value_539
        value_540 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_setPrototype_889_94afce0912(state)
        _roots.operands[-1].append(value_540)
        state.global_t2p_rt_message_clone_ts_setPrototype_889_1d32948741.value = value_540
        value_541 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_weakMapConstruct_b9a240d13e(state)
        _roots.operands[-1].append(value_541)
        state.global_t2p_rt_message_clone_ts_weakMapConstruct_47f60a2a99.value = value_541
        value_542 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_weakSetConstruct_d195258f36(state)
        _roots.operands[-1].append(value_542)
        state.global_t2p_rt_message_clone_ts_weakSetConstruct_7b92f80709.value = value_542
        value_543 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_weakMapPrototype_77b5c8f14d(state)
        _roots.operands[-1].append(value_543)
        state.global_t2p_rt_message_clone_ts_weakMapPrototype_25354244e0.value = value_543
        value_544 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_weakSetPrototype_0e8cd64338(state)
        _roots.operands[-1].append(value_544)
        state.global_t2p_rt_message_clone_ts_weakSetPrototype_77d1fd1dd4.value = value_544
        value_545 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_baseToString_916_ddf2fc855e(state)
        _roots.operands[-1].append(value_545)
        state.global_t2p_rt_message_clone_ts_baseToString_916_a6c56ff90c.value = value_545
        value_546 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_driving_1174___ini_baa7f56c1f(state)
        state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = value_546
        value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_547)
        state._heap.poll()
        state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1.value = value_547
        value_548 = unit_be57b8cdc201.fn_t2p_rt_json_ts_hexDigits_10612___initial_a233114116(state)
        state.global_t2p_rt_json_ts_hexDigits_10612____1579b10a8b.value = value_548
        value_549 = unit_f957848ece40.fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb(state)
        _roots.operands[-1].append(value_549)
        state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8.value = value_549
        value_550 = unit_9740c4ec9700.fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645(state)
        _roots.operands[-1].append(value_550)
        state.global_t2p_rt_uri_component_ts_binding_209____d633017feb.value = value_550
        value_551 = unit_9740c4ec9700.fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679(state)
        _roots.operands[-1].append(value_551)
        state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad.value = value_551
        value_552 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_552)
        state._heap.poll()
        state.global_t2p_rt_regexp_ts_regExpGlobalCache_1712__3f2c4db982.value = value_552
        value_553 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpPrototype_1769____53061eb439(state)
        _roots.operands[-1].append(value_553)
        state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.value = value_553
        value_554 = unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpIteratorPrototype_a47c192330(state)
        _roots.operands[-1].append(value_554)
        state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_483d97931b.value = value_554
        value_555 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_1993_done___ini_c04cbb44f3(state)
        state.global_t2p_rt_regexp_ts_t2p_top_1993_done____72a989db1e.value = value_555
        value_556 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_compiledSources_2061____8cae46219e(state)
        _roots.operands[-1].append(value_556)
        state.global_t2p_rt_regexp_ts_compiledSources_2061____f9c8ae2487.value = value_556
        value_557 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_compiledPrograms_2099___6cc8f78fec(state)
        _roots.operands[-1].append(value_557)
        state.global_t2p_rt_regexp_ts_compiledPrograms_2099___5d3a2a52bf.value = value_557
        value_558 = unit_8464c6923070.fn_t2p_rt_regexp_ts_compiledFlags_2144___in_a1d135af0e(state)
        _roots.operands[-1].append(value_558)
        state.global_t2p_rt_regexp_ts_compiledFlags_2144____84859af525.value = value_558
        value_559 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_caseAliases_2179___init_573226a83f(state)
        _roots.operands[-1].append(value_559)
        state.global_t2p_rt_regexp_ts_caseAliases_2179____ac7f1b23b9.value = value_559
        value_560 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_560)
        state._heap.poll()
        state.global_t2p_rt_regexp_ts_builtinExec_50486____71d01df8b7.value = value_560
        value_561 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_66293_done___in_35c72fb55b(state)
        state.global_t2p_rt_regexp_ts_t2p_top_66293_done____3b8de0af26.value = value_561
        value_562 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_top_66356_done___in_205cc5db4e(state)
        state.global_t2p_rt_regexp_ts_t2p_top_66356_done____1c4354280f.value = value_562
        value_563 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_66424_done___in_40e79389de(state)
        state.global_t2p_rt_regexp_ts_t2p_top_66424_done____8f6aa9597e.value = value_563
        value_564 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_66523_done___in_62f4819809(state)
        state.global_t2p_rt_regexp_ts_t2p_top_66523_done____0468036a94.value = value_564
        value_565 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_66634_done___in_47291446a1(state)
        state.global_t2p_rt_regexp_ts_t2p_top_66634_done____b755f90bd2.value = value_565
        value_566 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_66755_done___in_29899f1f4e(state)
        state.global_t2p_rt_regexp_ts_t2p_top_66755_done____4ee944cb63.value = value_566
        value_567 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_66873_done___in_014b9d34b2(state)
        state.global_t2p_rt_regexp_ts_t2p_top_66873_done____6f9ab0d1cc.value = value_567
        value_568 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_67000_done___in_026fc6d565(state)
        state.global_t2p_rt_regexp_ts_t2p_top_67000_done____c1fa918eb8.value = value_568
        value_569 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_67135_done___in_90b56eec11(state)
        state.global_t2p_rt_regexp_ts_t2p_top_67135_done____142404c4ec.value = value_569
        value_570 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_67268_done___in_a0441a6f5b(state)
        state.global_t2p_rt_regexp_ts_t2p_top_67268_done____01515bdc27.value = value_570
        value_571 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_t2p_top_67395_done___in_4a1ee548c8(state)
        state.global_t2p_rt_regexp_ts_t2p_top_67395_done____d42a948120.value = value_571
        value_572 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_top_67524_done___in_82cb3dfe63(state)
        state.global_t2p_rt_regexp_ts_t2p_top_67524_done____a6ca91f8c7.value = value_572
        value_573 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_67652_done___in_00d482353e(state)
        state.global_t2p_rt_regexp_ts_t2p_top_67652_done____8f098e5536.value = value_573
        value_574 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_67787_done___in_c4dfc9149c(state)
        state.global_t2p_rt_regexp_ts_t2p_top_67787_done____2d4b90bda3.value = value_574
        value_575 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_67925_done___in_1078e93f45(state)
        state.global_t2p_rt_regexp_ts_t2p_top_67925_done____f65314703e.value = value_575
        value_576 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_68040_done___in_a7428545b5(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68040_done____89a8ad624e.value = value_576
        value_577 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_68175_done___in_6c8fe7d326(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68175_done____4ac6c3ff3a.value = value_577
        value_578 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_68314_done___in_f5ecb3815d(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68314_done____72ce7c440b.value = value_578
        value_579 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_68462_done___in_29eb5fcaa4(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68462_done____d38f325ed6.value = value_579
        value_580 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_68607_done___in_0b1cf173da(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68607_done____dcac03bf10.value = value_580
        value_581 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_68749_done___in_682d7af0d1(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68749_done____a4d6988c3a.value = value_581
        value_582 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_68888_done___in_85e65a1efb(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68888_done____9409b87a3f.value = value_582
        value_583 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_68951_done___in_f8f7a9aeee(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68951_done____25eec1e335.value = value_583
        value_584 = unit_a15cf9477fc1.fn_t2p_rt_intl_time_zones_ts_intlTimeZones__41fa1bdde5(state)
        _roots.operands[-1].append(value_584)
        state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4.value = value_584
        value_585 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_zones_11_be3d282497(state)
        _roots.operands[-1].append(value_585)
        state.global_t2p_rt_intl_date_time_format_ts_zones_11_b9cdc45813.value = value_585
        value_586 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_prototyp_2b79d38f97(state)
        _roots.operands[-1].append(value_586)
        state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.value = value_586
        value_587 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_duration_25bb44a1a6(state)
        _roots.operands[-1].append(value_587)
        state.global_t2p_rt_intl_date_time_format_ts_duration_14ee7a1ebc.value = value_587
        value_588 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_classVal_0cb8335559(state)
        _roots.operands[-1].append(value_588)
        state.global_t2p_rt_intl_date_time_format_ts_classVal_11cc11f520.value = value_588
        value_589 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_monthStarts_1162___i_4056c04c43(state)
        _roots.operands[-1].append(value_589)
        state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be.value = value_589
        value_590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_590)
        state._heap.poll()
        state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.value = value_590
        value_591 = unit_e5eebd9d5d41.fn_t2p_rt_date_ts_weekdays_3846___initializ_3f630cc6a6(state)
        _roots.operands[-1].append(value_591)
        state.global_t2p_rt_date_ts_weekdays_3846____948304dacc.value = value_591
        value_592 = unit_e5eebd9d5d41.fn_t2p_rt_date_ts_months_3917___initializer_57bfd0e40e(state)
        _roots.operands[-1].append(value_592)
        state.global_t2p_rt_date_ts_months_3917____2c11a4df4e.value = value_592
        value_593 = unit_2c61c2303840.fn_t2p_rt_grapheme_break_table_ts_graphemeR_1a55ce4cd3(state)
        _roots.operands[-1].append(value_593)
        state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b.value = value_593
        value_594 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261(state)
        _roots.operands[-1].append(value_594)
        state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6.value = value_594
        value_595 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45(state)
        _roots.operands[-1].append(value_595)
        state.global_t2p_rt_intl_segmenter_ts_ended_1667____6b6ad0e158.value = value_595
        value_596 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_segmenters_1715_b2c57087a9(state)
        _roots.operands[-1].append(value_596)
        state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162.value = value_596
        value_597 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_segmented_1780__f1e439c6e4(state)
        _roots.operands[-1].append(value_597)
        state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.value = value_597
        value_598 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_iterations_1846_fd111c2861(state)
        _roots.operands[-1].append(value_598)
        state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86.value = value_598
        value_599 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d(state)
        _roots.operands[-1].append(value_599)
        state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02.value = value_599
        value_600 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219(state)
        _roots.operands[-1].append(value_600)
        state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8.value = value_600
        value_601 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_CR_2168___initi_6eb73a3c24(state)
        state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6.value = value_601
        value_602 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_LF_2173___initi_f5966b33f4(state)
        state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61.value = value_602
        value_603 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_CONTROL_2178____d28cc0e2ae(state)
        state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5.value = value_603
        value_604 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_EXTEND_2188___i_7001d4e82c(state)
        state.global_t2p_rt_intl_segmenter_ts_EXTEND_2188____0424650c33.value = value_604
        value_605 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_5c66b0ba41(state)
        state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3.value = value_605
        value_606 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_LINKER_2215___i_b1a22b62ce(state)
        state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87.value = value_606
        value_607 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_ZWJ_2224___init_f74ba4c8a5(state)
        state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c.value = value_607
        value_608 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_REGIONAL_2230___d0798962cd(state)
        state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.value = value_608
        value_609 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_PREPEND_2241____d0bc8ed0f7(state)
        state.global_t2p_rt_intl_segmenter_ts_PREPEND_2241____b6e7926486.value = value_609
        value_610 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_SPACING_2251____bac55226e3(state)
        state.global_t2p_rt_intl_segmenter_ts_SPACING_2251____d68a4b569d.value = value_610
        value_611 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___381e924d76(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983.value = value_611
        value_612 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___0d2761bcb3(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800.value = value_612
        value_613 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___c26925510d(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1.value = value_613
        value_614 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__305153bf55(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf.value = value_614
        value_615 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_bce7b5182c(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c.value = value_615
        value_616 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_2d37ed8c19(state)
        state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488.value = value_616
        value_617 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_CONSONANT_2341__57b1662bd2(state)
        state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994.value = value_617
        value_618 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c(state)
        _roots.operands[-1].append(value_618)
        state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.value = value_618
        value_619 = unit_1165fc0d5f66.fn_t2p_rt_decorators_ts_decorations_1597____7ff8cc77d2(state)
        _roots.operands[-1].append(value_619)
        state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597.value = value_619
        value_620 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_running_1776___initi_82935e23da(state)
        _roots.operands[-1].append(value_620)
        state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.value = value_620
        value_621 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_states_2169___initia_5592357fe3(state)
        _roots.operands[-1].append(value_621)
        state.global_t2p_rt_generator_ts_states_2169____fb8c907eca.value = value_621
        value_622 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_missingState_2241____71807e0499(state)
        _roots.operands[-1].append(value_622)
        state.global_t2p_rt_generator_ts_missingState_2241____a4f5444e10.value = value_622
        value_623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_623)
        state._heap.poll()
        state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.value = value_623
        value_624 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_entityNames_553___initiali_935751f928(state)
        _roots.operands[-1].append(value_624)
        state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e.value = value_624
        value_625 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_entityValues_2764___initia_9f59772407(state)
        _roots.operands[-1].append(value_625)
        state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484.value = value_625
        value_626 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_receivers_911___4ac2d11858(state)
        _roots.operands[-1].append(value_626)
        state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707.value = value_626
        value_627 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_missing_976___i_feb8634a54(state)
        _roots.operands[-1].append(value_627)
        state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3.value = value_627
        value_628 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_classFieldKeys__abd93fbe23(state)
        _roots.operands[-1].append(value_628)
        state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246.value = value_628
        value_629 = unit_52c46920150d.fn_t2p_rt_portable_uuid_v4___uuid_pool___in_c26b8c47b4(state)
        _roots.operands[-1].append(value_629)
        state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6.value = value_629
        value_630 = unit_52c46920150d.fn_t2p_rt_portable_uuid_v4___uuid_batch___i_9c06317cca(state)
        state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68.value = value_630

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
            raise KeyError(name)

    def run(self):
        return None
