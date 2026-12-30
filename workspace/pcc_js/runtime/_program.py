# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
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
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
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
        state.global_t2p_rt_unicode_properties_ts_unicodeRegE_a04c12644a = _Cell(value_5, True)
        state._global_roots.append(state.global_t2p_rt_unicode_properties_ts_unicodeRegE_a04c12644a)
        value_6 = _roots.keep('')
        state.global_t2p_rt_unicode_properties_ts_legacyRegEx_fa677c0d73 = _Cell(value_6, True)
        state._global_roots.append(state.global_t2p_rt_unicode_properties_ts_legacyRegEx_fa677c0d73)
        value_7 = _roots.keep('')
        state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b = _Cell(value_7, True)
        state._global_roots.append(state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b)
        value_8 = _roots.keep(0.0)
        state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c = _Cell(value_8, True)
        state._global_roots.append(state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c)
        value_9 = _roots.keep(0.0)
        state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364 = _Cell(value_9, True)
        state._global_roots.append(state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364)
        value_10 = _roots.keep(None)
        state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61 = _Cell(value_10, True)
        state._global_roots.append(state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61)
        value_11 = _roots.keep(None)
        state.global_t2p_rt_core_ts_executionScope_2295____c13518979b = _Cell(value_11, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_executionScope_2295____c13518979b)
        value_12 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6 = _Cell(value_12, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6)
        value_13 = _roots.keep(_storage._zero_dd13e61ea76522())
        state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590 = _Cell(value_13, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590)
        value_14 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb = _Cell(value_14, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb)
        value_15 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486 = _Cell(value_15, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486)
        value_16 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35 = _Cell(value_16, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35)
        value_17 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e = _Cell(value_17, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e)
        value_18 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e = _Cell(value_18, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e)
        value_19 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019 = _Cell(value_19, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019)
        value_20 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23 = _Cell(value_20, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23)
        value_21 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4 = _Cell(value_21, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4)
        value_22 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a = _Cell(value_22, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a)
        value_23 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2 = _Cell(value_23, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2)
        value_24 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06 = _Cell(value_24, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06)
        value_25 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88 = _Cell(value_25, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88)
        value_26 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db = _Cell(value_26, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db)
        value_27 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8 = _Cell(value_27, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8)
        value_28 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_parseIntCache_15336____5e34ce00f5 = _Cell(value_28, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_parseIntCache_15336____5e34ce00f5)
        value_29 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6 = _Cell(value_29, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6)
        value_30 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de = _Cell(value_30, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de)
        value_31 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0 = _Cell(value_31, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0)
        value_32 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52 = _Cell(value_32, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52)
        value_33 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5 = _Cell(value_33, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5)
        value_34 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_generatorFunctionPrototyp_5c24217f41 = _Cell(value_34, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_generatorFunctionPrototyp_5c24217f41)
        value_35 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_2a6c2fef2d = _Cell(value_35, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_2a6c2fef2d)
        value_36 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_nextSymbolHash_16382____be7a0c4b8a = _Cell(value_36, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_nextSymbolHash_16382____be7a0c4b8a)
        value_37 = _roots.keep(None)
        state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c = _Cell(value_37, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c)
        value_38 = _roots.keep(None)
        state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288 = _Cell(value_38, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288)
        value_39 = _roots.keep(None)
        state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b = _Cell(value_39, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b)
        value_40 = _roots.keep(None)
        state.global_t2p_rt_core_ts_indexedCollections_28171__2c642165b1 = _Cell(value_40, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_indexedCollections_28171__2c642165b1)
        value_41 = _roots.keep(None)
        state.global_t2p_rt_core_ts_jsTypedArrayNames_53184___0170a8f6a2 = _Cell(value_41, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_jsTypedArrayNames_53184___0170a8f6a2)
        value_42 = _roots.keep(None)
        state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2 = _Cell(value_42, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2)
        value_43 = _roots.keep(None)
        state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a = _Cell(value_43, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a)
        value_44 = _roots.keep(None)
        state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958 = _Cell(value_44, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958)
        value_45 = _roots.keep(None)
        state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713 = _Cell(value_45, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713)
        value_46 = _roots.keep(None)
        state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace = _Cell(value_46, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace)
        value_47 = _roots.keep(None)
        state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0 = _Cell(value_47, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0)
        value_48 = _roots.keep(None)
        state.global_t2p_rt_core_ts_compiledFunctionBodies_75_b8a1ab4f67 = _Cell(value_48, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_compiledFunctionBodies_75_b8a1ab4f67)
        value_49 = _roots.keep(None)
        state.global_t2p_rt_core_ts_scopeCompiler_76515____ff5d822d32 = _Cell(value_49, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_scopeCompiler_76515____ff5d822d32)
        value_50 = _roots.keep(None)
        state.global_t2p_rt_core_ts_nativeAllocators_83630____7cabd943c1 = _Cell(value_50, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_nativeAllocators_83630____7cabd943c1)
        value_51 = _roots.keep(None)
        state.global_t2p_rt_core_ts_sourceDerivedClasses_8620_8b8f53a77c = _Cell(value_51, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_sourceDerivedClasses_8620_8b8f53a77c)
        value_52 = _roots.keep(None)
        state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b = _Cell(value_52, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b)
        value_53 = _roots.keep(None)
        state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f = _Cell(value_53, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f)
        value_54 = _roots.keep(None)
        state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47 = _Cell(value_54, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47)
        value_55 = _roots.keep(None)
        state.global_t2p_rt_core_ts_absentStack_106089____a2ffa7fadc = _Cell(value_55, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_absentStack_106089____a2ffa7fadc)
        value_56 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_stackGetter_107438____fd6e5482e7 = _Cell(value_56, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stackGetter_107438____fd6e5482e7)
        value_57 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_stackSetter_107487____2094d6ff6c = _Cell(value_57, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stackSetter_107487____2094d6ff6c)
        value_58 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24 = _Cell(value_58, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24)
        value_59 = _roots.keep(None)
        state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b = _Cell(value_59, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b)
        value_60 = _roots.keep(None)
        state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22 = _Cell(value_60, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22)
        value_61 = _roots.keep(None)
        state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558 = _Cell(value_61, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558)
        value_62 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3 = _Cell(value_62, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3)
        value_63 = _roots.keep(None)
        state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71 = _Cell(value_63, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71)
        value_64 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4 = _Cell(value_64, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4)
        value_65 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____d20610b548 = _Cell(value_65, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____d20610b548)
        value_66 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577 = _Cell(value_66, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577)
        value_67 = _roots.keep(None)
        state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515 = _Cell(value_67, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515)
        value_68 = _roots.keep('')
        state.global_t2p_rt_core_ts_indexedText_162159____88cda5ca1b = _Cell(value_68, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_indexedText_162159____88cda5ca1b)
        value_69 = _roots.keep(None)
        state.global_t2p_rt_core_ts_indexedUnits_162180____4b96d94820 = _Cell(value_69, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_indexedUnits_162180____4b96d94820)
        value_70 = _roots.keep(None)
        state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72 = _Cell(value_70, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72)
        value_71 = _roots.keep(None)
        state.global_t2p_rt_core_ts_asciiCollation_180489____70758bbc8c = _Cell(value_71, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asciiCollation_180489____70758bbc8c)
        value_72 = _roots.keep(None)
        state.global_t2p_rt_core_ts_uppercaseRows_189317____9307d9b5de = _Cell(value_72, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_uppercaseRows_189317____9307d9b5de)
        value_73 = _roots.keep(None)
        state.global_t2p_rt_core_ts_lowercaseRows_189352____65617edaa4 = _Cell(value_73, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_lowercaseRows_189352____65617edaa4)
        value_74 = _roots.keep(None)
        state.global_t2p_rt_core_ts_casedRanges_189385____4bc2f5ae27 = _Cell(value_74, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_casedRanges_189385____4bc2f5ae27)
        value_75 = _roots.keep(None)
        state.global_t2p_rt_core_ts_ignorableRanges_189416____0a468fbcbc = _Cell(value_75, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_ignorableRanges_189416____0a468fbcbc)
        value_76 = _roots.keep(None)
        state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c = _Cell(value_76, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c)
        value_77 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015 = _Cell(value_77, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015)
        value_78 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf = _Cell(value_78, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf)
        value_79 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74 = _Cell(value_79, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74)
        value_80 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6 = _Cell(value_80, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6)
        value_81 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3 = _Cell(value_81, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3)
        value_82 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271245_done____59c40b4114 = _Cell(value_82, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271245_done____59c40b4114)
        value_83 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271328_done____8605c83f30 = _Cell(value_83, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271328_done____8605c83f30)
        value_84 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271386_done____fba98fecf2 = _Cell(value_84, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271386_done____fba98fecf2)
        value_85 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271515_done____e586013948 = _Cell(value_85, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271515_done____e586013948)
        value_86 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271689_done____e3fc089683 = _Cell(value_86, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271689_done____e3fc089683)
        value_87 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271778_done____27b9c08364 = _Cell(value_87, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271778_done____27b9c08364)
        value_88 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271868_done____dcd88fb78e = _Cell(value_88, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271868_done____dcd88fb78e)
        value_89 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_271971_done____99fb3bc2b0 = _Cell(value_89, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_271971_done____99fb3bc2b0)
        value_90 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272077_done____f24bd84310 = _Cell(value_90, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272077_done____f24bd84310)
        value_91 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272180_done____0ba90f55b9 = _Cell(value_91, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272180_done____0ba90f55b9)
        value_92 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272295_done____c9187211ea = _Cell(value_92, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272295_done____c9187211ea)
        value_93 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272379_done____86c0ec44d0 = _Cell(value_93, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272379_done____86c0ec44d0)
        value_94 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272417_done____0f9cdd919f = _Cell(value_94, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272417_done____0f9cdd919f)
        value_95 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272469_done____92c8809c58 = _Cell(value_95, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272469_done____92c8809c58)
        value_96 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272569_done____e7d327660f = _Cell(value_96, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272569_done____e7d327660f)
        value_97 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272612_done____7d7c5f3e82 = _Cell(value_97, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272612_done____7d7c5f3e82)
        value_98 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272653_done____e43316dfbc = _Cell(value_98, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272653_done____e43316dfbc)
        value_99 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272702_done____ce93dfcf5d = _Cell(value_99, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272702_done____ce93dfcf5d)
        value_100 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272747_done____2ca6c0f578 = _Cell(value_100, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272747_done____2ca6c0f578)
        value_101 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272796_done____d4a9eccc64 = _Cell(value_101, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272796_done____d4a9eccc64)
        value_102 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272839_done____cc9219850f = _Cell(value_102, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272839_done____cc9219850f)
        value_103 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272890_done____2d8d0db651 = _Cell(value_103, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272890_done____2d8d0db651)
        value_104 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272931_done____5615f3dd9d = _Cell(value_104, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272931_done____5615f3dd9d)
        value_105 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_272978_done____5c83a6f81c = _Cell(value_105, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_272978_done____5c83a6f81c)
        value_106 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273021_done____5b2eb97d6d = _Cell(value_106, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273021_done____5b2eb97d6d)
        value_107 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273070_done____6d884d4e9e = _Cell(value_107, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273070_done____6d884d4e9e)
        value_108 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273119_done____a0a51f3af0 = _Cell(value_108, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273119_done____a0a51f3af0)
        value_109 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273162_done____698707d375 = _Cell(value_109, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273162_done____698707d375)
        value_110 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273207_done____5d001b7d9f = _Cell(value_110, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273207_done____5d001b7d9f)
        value_111 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273250_done____baba4b0d68 = _Cell(value_111, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273250_done____baba4b0d68)
        value_112 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273303_done____63e668badb = _Cell(value_112, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273303_done____63e668badb)
        value_113 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273354_done____3086eeb559 = _Cell(value_113, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273354_done____3086eeb559)
        value_114 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273415_done____f0b0fc65d7 = _Cell(value_114, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273415_done____f0b0fc65d7)
        value_115 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273472_done____2006faab3e = _Cell(value_115, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273472_done____2006faab3e)
        value_116 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273523_done____b47a48db09 = _Cell(value_116, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273523_done____b47a48db09)
        value_117 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273572_done____f8232ab964 = _Cell(value_117, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273572_done____f8232ab964)
        value_118 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273617_done____628cdff494 = _Cell(value_118, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273617_done____628cdff494)
        value_119 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273664_done____95ee8dc526 = _Cell(value_119, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273664_done____95ee8dc526)
        value_120 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273711_done____69d0c1b329 = _Cell(value_120, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273711_done____69d0c1b329)
        value_121 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273758_done____635ad32195 = _Cell(value_121, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273758_done____635ad32195)
        value_122 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273855_done____acb4187eec = _Cell(value_122, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273855_done____acb4187eec)
        value_123 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_273970_done____03d1ec02bc = _Cell(value_123, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_273970_done____03d1ec02bc)
        value_124 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274079_done____761e1510f3 = _Cell(value_124, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274079_done____761e1510f3)
        value_125 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274128_done____b1fa4c351d = _Cell(value_125, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274128_done____b1fa4c351d)
        value_126 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274185_done____5c6ac87362 = _Cell(value_126, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274185_done____5c6ac87362)
        value_127 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274244_done____8e08d4c095 = _Cell(value_127, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274244_done____8e08d4c095)
        value_128 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274285_done____11b7529ff5 = _Cell(value_128, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274285_done____11b7529ff5)
        value_129 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274336_done____2baa28fae8 = _Cell(value_129, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274336_done____2baa28fae8)
        value_130 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274395_done____d4eb0d5d97 = _Cell(value_130, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274395_done____d4eb0d5d97)
        value_131 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274448_done____ce8b34c20c = _Cell(value_131, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274448_done____ce8b34c20c)
        value_132 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274505_done____cce5be36ea = _Cell(value_132, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274505_done____cce5be36ea)
        value_133 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274558_done____177047d541 = _Cell(value_133, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274558_done____177047d541)
        value_134 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274605_done____65a81e17f6 = _Cell(value_134, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274605_done____65a81e17f6)
        value_135 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274660_done____f811c513c2 = _Cell(value_135, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274660_done____f811c513c2)
        value_136 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274709_done____74dedd1673 = _Cell(value_136, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274709_done____74dedd1673)
        value_137 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274754_done____6f015d685b = _Cell(value_137, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274754_done____6f015d685b)
        value_138 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274809_done____7418067368 = _Cell(value_138, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274809_done____7418067368)
        value_139 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274860_done____b3ddc11d6d = _Cell(value_139, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274860_done____b3ddc11d6d)
        value_140 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274914_done____742ffb18e0 = _Cell(value_140, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274914_done____742ffb18e0)
        value_141 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_274967_done____82d532637c = _Cell(value_141, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_274967_done____82d532637c)
        value_142 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275020_done____6d36263ded = _Cell(value_142, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275020_done____6d36263ded)
        value_143 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275069_done____79958cd786 = _Cell(value_143, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275069_done____79958cd786)
        value_144 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275118_done____79b534d6b3 = _Cell(value_144, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275118_done____79b534d6b3)
        value_145 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275167_done____850b6426fe = _Cell(value_145, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275167_done____850b6426fe)
        value_146 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275214_done____22a26cf6e6 = _Cell(value_146, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275214_done____22a26cf6e6)
        value_147 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275265_done____506773cd0d = _Cell(value_147, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275265_done____506773cd0d)
        value_148 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275322_done____e7aa116c2e = _Cell(value_148, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275322_done____e7aa116c2e)
        value_149 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275369_done____2a36cae8f2 = _Cell(value_149, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275369_done____2a36cae8f2)
        value_150 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275422_done____bd69313cf8 = _Cell(value_150, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275422_done____bd69313cf8)
        value_151 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275471_done____3ea240485f = _Cell(value_151, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275471_done____3ea240485f)
        value_152 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275534_done____68e11dc320 = _Cell(value_152, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275534_done____68e11dc320)
        value_153 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275589_done____ede3922d57 = _Cell(value_153, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275589_done____ede3922d57)
        value_154 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275650_done____588740802a = _Cell(value_154, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275650_done____588740802a)
        value_155 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275711_done____1186034d26 = _Cell(value_155, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275711_done____1186034d26)
        value_156 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275770_done____e49902c7fd = _Cell(value_156, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275770_done____e49902c7fd)
        value_157 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275829_done____4d6467759e = _Cell(value_157, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275829_done____4d6467759e)
        value_158 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275900_done____3e0d7140f9 = _Cell(value_158, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275900_done____3e0d7140f9)
        value_159 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_275971_done____13c0f9b19a = _Cell(value_159, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_275971_done____13c0f9b19a)
        value_160 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_276024_done____eb3464e43b = _Cell(value_160, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_276024_done____eb3464e43b)
        value_161 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_276076_done____31a7d96812 = _Cell(value_161, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_276076_done____31a7d96812)
        value_162 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_276127_done____d425e110cf = _Cell(value_162, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_276127_done____d425e110cf)
        value_163 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_276336_done____11dde1e0fb = _Cell(value_163, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_276336_done____11dde1e0fb)
        value_164 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_276416_done____3103fd7fe3 = _Cell(value_164, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_276416_done____3103fd7fe3)
        value_165 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_276494_done____6f7be826d0 = _Cell(value_165, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_276494_done____6f7be826d0)
        value_166 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_276511_done____8a0fd655dd = _Cell(value_166, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_276511_done____8a0fd655dd)
        value_167 = _roots.keep(None)
        state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8 = _Cell(value_167, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8)
        value_168 = _roots.keep(None)
        state.global_t2p_rt_core_ts_stringIteratorPrototype_2_1409278f90 = _Cell(value_168, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stringIteratorPrototype_2_1409278f90)
        value_169 = _roots.keep(None)
        state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1 = _Cell(value_169, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1)
        value_170 = _roots.keep(None)
        state.global_t2p_rt_core_ts_setIteratorPrototype_2769_1f39d48c7e = _Cell(value_170, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_setIteratorPrototype_2769_1f39d48c7e)
        value_171 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d = _Cell(value_171, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d)
        value_172 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794 = _Cell(value_172, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794)
        value_173 = _roots.keep(None)
        state.global_t2p_rt_core_ts_weakRefTargets_294036____7059116e4b = _Cell(value_173, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakRefTargets_294036____7059116e4b)
        value_174 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a = _Cell(value_174, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a)
        value_175 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_nextCollectionHash_303859_499d2aee53 = _Cell(value_175, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_nextCollectionHash_303859_499d2aee53)
        value_176 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7 = _Cell(value_176, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7)
        value_177 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb = _Cell(value_177, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb)
        value_178 = _roots.keep(False)
        state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed = _Cell(value_178, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed)
        value_179 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmJobFinalizers_404650_f745d10765 = _Cell(value_179, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobFinalizers_404650_f745d10765)
        value_180 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmEntryChecks_404689___7b8ae8923f = _Cell(value_180, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmEntryChecks_404689___7b8ae8923f)
        value_181 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmExit_404749____fc236f4270 = _Cell(value_181, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmExit_404749____fc236f4270)
        value_182 = _roots.keep(False)
        state.global_t2p_rt_core_ts_realmExitInstalled_404786_c7b32c367b = _Cell(value_182, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmExitInstalled_404786_c7b32c367b)
        value_183 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c = _Cell(value_183, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c)
        value_184 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmHostRelease_404893___1f7f74d884 = _Cell(value_184, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmHostRelease_404893___1f7f74d884)
        value_185 = _roots.keep(False)
        state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c = _Cell(value_185, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c)
        value_186 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408295_done____053a42b368 = _Cell(value_186, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408295_done____053a42b368)
        value_187 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408467_done____7f2333f395 = _Cell(value_187, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408467_done____7f2333f395)
        value_188 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408485_done____0cdf48698e = _Cell(value_188, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408485_done____0cdf48698e)
        value_189 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408502_done____0ed49d285f = _Cell(value_189, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408502_done____0ed49d285f)
        value_190 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408565_done____d7f98b3522 = _Cell(value_190, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408565_done____d7f98b3522)
        value_191 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408632_done____4cb4e6ad5c = _Cell(value_191, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408632_done____4cb4e6ad5c)
        value_192 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408669_done____e9eaedc909 = _Cell(value_192, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408669_done____e9eaedc909)
        value_193 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408730_done____a6e3cd512c = _Cell(value_193, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408730_done____a6e3cd512c)
        value_194 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408793_done____42cd63a01a = _Cell(value_194, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408793_done____42cd63a01a)
        value_195 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408857_done____23f3d71f92 = _Cell(value_195, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408857_done____23f3d71f92)
        value_196 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_408919_done____e4a736aef8 = _Cell(value_196, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_408919_done____e4a736aef8)
        value_197 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_409038_done____8c07857251 = _Cell(value_197, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_409038_done____8c07857251)
        value_198 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_409112_done____e4acf39b0b = _Cell(value_198, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_409112_done____e4acf39b0b)
        value_199 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_409189_done____f79388fbba = _Cell(value_199, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_409189_done____f79388fbba)
        value_200 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_409250_done____ba1a456420 = _Cell(value_200, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_409250_done____ba1a456420)
        value_201 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_409289_done____2cc3a17ded = _Cell(value_201, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_409289_done____2cc3a17ded)
        value_202 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c = _Cell(value_202, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c)
        value_203 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804 = _Cell(value_203, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804)
        value_204 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71 = _Cell(value_204, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71)
        value_205 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b = _Cell(value_205, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b)
        value_206 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71 = _Cell(value_206, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71)
        value_207 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_t2p_top_1652_done____6524aab229 = _Cell(value_207, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_t2p_top_1652_done____6524aab229)
        value_208 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_t2p_top_24917_done____d2beb3a27a = _Cell(value_208, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_t2p_top_24917_done____d2beb3a27a)
        value_209 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f = _Cell(value_209, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f)
        value_210 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3 = _Cell(value_210, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3)
        value_211 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc = _Cell(value_211, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc)
        value_212 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b = _Cell(value_212, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b)
        value_213 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e = _Cell(value_213, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e)
        value_214 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040 = _Cell(value_214, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040)
        value_215 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16 = _Cell(value_215, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16)
        value_216 = _roots.keep(0.0)
        state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068 = _Cell(value_216, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068)
        value_217 = _roots.keep(None)
        state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47 = _Cell(value_217, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47)
        value_218 = _roots.keep(None)
        state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463 = _Cell(value_218, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463)
        value_219 = _roots.keep(None)
        state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2 = _Cell(value_219, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2)
        value_220 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2 = _Cell(value_220, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2)
        value_221 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f = _Cell(value_221, True)
        state._global_roots.append(state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f)
        value_222 = _roots.keep(None)
        state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f = _Cell(value_222, True)
        state._global_roots.append(state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f)
        value_223 = _roots.keep(False)
        state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2 = _Cell(value_223, True)
        state._global_roots.append(state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2)
        value_224 = _roots.keep(False)
        state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1 = _Cell(value_224, True)
        state._global_roots.append(state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1)
        value_225 = _roots.keep(0.0)
        state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47 = _Cell(value_225, True)
        state._global_roots.append(state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47)
        value_226 = _roots.keep(None)
        state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09 = _Cell(value_226, True)
        state._global_roots.append(state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09)
        value_227 = _roots.keep(None)
        state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109 = _Cell(value_227, True)
        state._global_roots.append(state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109)
        value_228 = _roots.keep(False)
        state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a = _Cell(value_228, True)
        state._global_roots.append(state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a)
        value_229 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_mapPrototype_885_e44c8af49e = _Cell(value_229, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_mapPrototype_885_e44c8af49e)
        value_230 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_setPrototype_890_fe35d4546f = _Cell(value_230, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_setPrototype_890_fe35d4546f)
        value_231 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_weakMapConstruct_759e0f06c3 = _Cell(value_231, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakMapConstruct_759e0f06c3)
        value_232 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_weakSetConstruct_8964eccd56 = _Cell(value_232, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakSetConstruct_8964eccd56)
        value_233 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_weakMapPrototype_4f1e1afbd2 = _Cell(value_233, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakMapPrototype_4f1e1afbd2)
        value_234 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_weakSetPrototype_083d7cdcfb = _Cell(value_234, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakSetPrototype_083d7cdcfb)
        value_235 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_message_clone_ts_baseToString_917_98aa3e5e4a = _Cell(value_235, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_baseToString_917_98aa3e5e4a)
        value_236 = _roots.keep(False)
        state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72 = _Cell(value_236, True)
        state._global_roots.append(state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72)
        value_237 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1 = _Cell(value_237, True)
        state._global_roots.append(state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1)
        value_238 = _roots.keep('')
        state.global_t2p_rt_json_ts_hexDigits_10612____1579b10a8b = _Cell(value_238, True)
        state._global_roots.append(state.global_t2p_rt_json_ts_hexDigits_10612____1579b10a8b)
        value_239 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8 = _Cell(value_239, True)
        state._global_roots.append(state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8)
        value_240 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_uri_component_ts_binding_209____d633017feb = _Cell(value_240, True)
        state._global_roots.append(state.global_t2p_rt_uri_component_ts_binding_209____d633017feb)
        value_241 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad = _Cell(value_241, True)
        state._global_roots.append(state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad)
        value_242 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_regexp_ts_regExpGlobalCache_1756__14bc3b6641 = _Cell(value_242, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_regExpGlobalCache_1756__14bc3b6641)
        value_243 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d = _Cell(value_243, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d)
        value_244 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae = _Cell(value_244, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae)
        value_245 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_2037_done____1b89f20c61 = _Cell(value_245, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_2037_done____1b89f20c61)
        value_246 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_compiledSources_2105____164e9ca691 = _Cell(value_246, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_compiledSources_2105____164e9ca691)
        value_247 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_compiledPrograms_2143___ac8a41d80b = _Cell(value_247, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_compiledPrograms_2143___ac8a41d80b)
        value_248 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_compiledFlags_2188____5508a645fa = _Cell(value_248, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_compiledFlags_2188____5508a645fa)
        value_249 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_unicodeFoldRows_2223____4f2c1defe6 = _Cell(value_249, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_unicodeFoldRows_2223____4f2c1defe6)
        value_250 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_legacyFoldRows_2260____875a4c1b03 = _Cell(value_250, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_legacyFoldRows_2260____875a4c1b03)
        value_251 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718 = _Cell(value_251, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718)
        value_252 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68170_done____41295eaa73 = _Cell(value_252, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68170_done____41295eaa73)
        value_253 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68233_done____6cd9af4ebb = _Cell(value_253, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68233_done____6cd9af4ebb)
        value_254 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68301_done____39efbc9569 = _Cell(value_254, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68301_done____39efbc9569)
        value_255 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68400_done____2cef7f5b50 = _Cell(value_255, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68400_done____2cef7f5b50)
        value_256 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68511_done____849e54a6ab = _Cell(value_256, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68511_done____849e54a6ab)
        value_257 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68632_done____7ea1080221 = _Cell(value_257, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68632_done____7ea1080221)
        value_258 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68750_done____e5a561e321 = _Cell(value_258, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68750_done____e5a561e321)
        value_259 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_68877_done____836423376e = _Cell(value_259, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_68877_done____836423376e)
        value_260 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_69012_done____1460f29f9e = _Cell(value_260, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_69012_done____1460f29f9e)
        value_261 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_69145_done____0b2a4b665d = _Cell(value_261, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_69145_done____0b2a4b665d)
        value_262 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_69272_done____fcc42ed057 = _Cell(value_262, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_69272_done____fcc42ed057)
        value_263 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_69401_done____4e992b57a7 = _Cell(value_263, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_69401_done____4e992b57a7)
        value_264 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_69529_done____937531f32d = _Cell(value_264, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_69529_done____937531f32d)
        value_265 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_69664_done____8c6cf95c94 = _Cell(value_265, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_69664_done____8c6cf95c94)
        value_266 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_69802_done____603c5fd6d8 = _Cell(value_266, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_69802_done____603c5fd6d8)
        value_267 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_69917_done____6e4a4d6a7f = _Cell(value_267, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_69917_done____6e4a4d6a7f)
        value_268 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_70052_done____07a41f107b = _Cell(value_268, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_70052_done____07a41f107b)
        value_269 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_70191_done____1c4f4f5545 = _Cell(value_269, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_70191_done____1c4f4f5545)
        value_270 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_70339_done____8c983f9bb9 = _Cell(value_270, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_70339_done____8c983f9bb9)
        value_271 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_70484_done____5de444fad8 = _Cell(value_271, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_70484_done____5de444fad8)
        value_272 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_70626_done____fa3782bb69 = _Cell(value_272, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_70626_done____fa3782bb69)
        value_273 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_70765_done____644ab5cc95 = _Cell(value_273, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_70765_done____644ab5cc95)
        value_274 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_70828_done____e274f5c258 = _Cell(value_274, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_70828_done____e274f5c258)
        value_275 = _roots.keep(None)
        state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4 = _Cell(value_275, True)
        state._global_roots.append(state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4)
        value_276 = _roots.keep(None)
        state.global_t2p_rt_intl_date_time_format_ts_zones_12_96eee09797 = _Cell(value_276, True)
        state._global_roots.append(state.global_t2p_rt_intl_date_time_format_ts_zones_12_96eee09797)
        value_277 = _roots.keep(None)
        state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead = _Cell(value_277, True)
        state._global_roots.append(state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead)
        value_278 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f = _Cell(value_278, True)
        state._global_roots.append(state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f)
        value_279 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea = _Cell(value_279, True)
        state._global_roots.append(state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea)
        value_280 = _roots.keep(None)
        state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be = _Cell(value_280, True)
        state._global_roots.append(state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be)
        value_281 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7 = _Cell(value_281, True)
        state._global_roots.append(state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7)
        value_282 = _roots.keep(None)
        state.global_t2p_rt_date_ts_weekdays_5208____91c2a1f733 = _Cell(value_282, True)
        state._global_roots.append(state.global_t2p_rt_date_ts_weekdays_5208____91c2a1f733)
        value_283 = _roots.keep(None)
        state.global_t2p_rt_date_ts_months_5279____d7548975c8 = _Cell(value_283, True)
        state._global_roots.append(state.global_t2p_rt_date_ts_months_5279____d7548975c8)
        value_284 = _roots.keep(None)
        state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b = _Cell(value_284, True)
        state._global_roots.append(state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b)
        value_285 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6 = _Cell(value_285, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6)
        value_286 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_ended_1667____6b6ad0e158 = _Cell(value_286, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_ended_1667____6b6ad0e158)
        value_287 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162 = _Cell(value_287, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162)
        value_288 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba = _Cell(value_288, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba)
        value_289 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86 = _Cell(value_289, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86)
        value_290 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02 = _Cell(value_290, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02)
        value_291 = _roots.keep(None)
        state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8 = _Cell(value_291, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8)
        value_292 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6 = _Cell(value_292, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6)
        value_293 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61 = _Cell(value_293, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61)
        value_294 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5 = _Cell(value_294, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5)
        value_295 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_EXTEND_2188____0424650c33 = _Cell(value_295, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_EXTEND_2188____0424650c33)
        value_296 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3 = _Cell(value_296, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3)
        value_297 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87 = _Cell(value_297, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87)
        value_298 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c = _Cell(value_298, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c)
        value_299 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434 = _Cell(value_299, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434)
        value_300 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_PREPEND_2241____b6e7926486 = _Cell(value_300, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_PREPEND_2241____b6e7926486)
        value_301 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_SPACING_2251____d68a4b569d = _Cell(value_301, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_SPACING_2251____d68a4b569d)
        value_302 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983 = _Cell(value_302, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983)
        value_303 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800 = _Cell(value_303, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800)
        value_304 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1 = _Cell(value_304, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1)
        value_305 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf = _Cell(value_305, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf)
        value_306 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c = _Cell(value_306, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c)
        value_307 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488 = _Cell(value_307, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488)
        value_308 = _roots.keep(0.0)
        state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994 = _Cell(value_308, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994)
        value_309 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b = _Cell(value_309, True)
        state._global_roots.append(state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b)
        value_310 = _roots.keep(None)
        state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597 = _Cell(value_310, True)
        state._global_roots.append(state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597)
        value_311 = _roots.keep(None)
        state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2 = _Cell(value_311, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2)
        value_312 = _roots.keep(None)
        state.global_t2p_rt_generator_ts_states_2169____fb8c907eca = _Cell(value_312, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_states_2169____fb8c907eca)
        value_313 = _roots.keep(None)
        state.global_t2p_rt_generator_ts_missingState_2241____a4f5444e10 = _Cell(value_313, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_missingState_2241____a4f5444e10)
        value_314 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c = _Cell(value_314, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c)
        value_315 = _roots.keep(None)
        state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e = _Cell(value_315, True)
        state._global_roots.append(state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e)
        value_316 = _roots.keep(None)
        state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484 = _Cell(value_316, True)
        state._global_roots.append(state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484)
        value_317 = _roots.keep(None)
        state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707 = _Cell(value_317, True)
        state._global_roots.append(state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707)
        value_318 = _roots.keep(None)
        state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3 = _Cell(value_318, True)
        state._global_roots.append(state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3)
        value_319 = _roots.keep(None)
        state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246 = _Cell(value_319, True)
        state._global_roots.append(state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246)
        value_320 = _roots.keep(_storage._zero_286a965f7ec2aa())
        state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6 = _Cell(value_320, True)
        state._global_roots.append(state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6)
        value_321 = _roots.keep(0)
        state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68 = _Cell(value_321, True)
        state._global_roots.append(state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68)
        value_322 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_unicodeProp_3f86dd3aba(state)
        _roots.operands[-1].append(value_322)
        state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1.value = value_322
        value_323 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_unicodeProp_691db270e8(state)
        _roots.operands[-1].append(value_323)
        state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98.value = value_323
        value_324 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_unicodeUppe_5c7b0d6ab6(state)
        state.global_t2p_rt_unicode_properties_ts_unicodeUppe_16bb16e18b.value = value_324
        value_325 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_unicodeLowe_984a4b5538(state)
        state.global_t2p_rt_unicode_properties_ts_unicodeLowe_a12578e6a9.value = value_325
        value_326 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_unicodeRegE_87717a5c86(state)
        state.global_t2p_rt_unicode_properties_ts_unicodeRegE_a04c12644a.value = value_326
        value_327 = unit_716063a2aab9.fn_t2p_rt_unicode_properties_ts_legacyRegEx_cd947ee9dd(state)
        state.global_t2p_rt_unicode_properties_ts_legacyRegEx_fa677c0d73.value = value_327
        value_328 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_alphabet_376___in_c423f1a7e1(state)
        state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b.value = value_328
        value_329 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_minimum_430___ini_44cd00b911(state)
        state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c.value = value_329
        value_330 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_LIMB_589___initi_a376f66c64(state)
        state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.value = value_330
        value_331 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_POW2_608___initi_198255784f(state)
        _roots.operands[-1].append(value_331)
        state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.value = value_331
        value_332 = unit_978244ecfe9e.fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4(state)
        _roots.operands[-1].append(value_332)
        state.global_t2p_rt_core_ts_executionScope_2295____c13518979b.value = value_332
        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_333)
        state._heap.poll()
        state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = value_333
        value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
        _roots.operands[-1].append(value_334)
        state._heap.poll()
        state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.value = value_334
        value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_335)
        state._heap.poll()
        state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb.value = value_335
        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_336)
        state._heap.poll()
        state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486.value = value_336
        value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_337)
        state._heap.poll()
        state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35.value = value_337
        value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_338)
        state._heap.poll()
        state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e.value = value_338
        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_339)
        state._heap.poll()
        state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e.value = value_339
        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_340)
        state._heap.poll()
        state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019.value = value_340
        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_341)
        state._heap.poll()
        state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23.value = value_341
        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_342)
        state._heap.poll()
        state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4.value = value_342
        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_343)
        state._heap.poll()
        state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a.value = value_343
        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_344)
        state._heap.poll()
        state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2.value = value_344
        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_345)
        state._heap.poll()
        state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06.value = value_345
        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_346)
        state._heap.poll()
        state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88.value = value_346
        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_347)
        state._heap.poll()
        state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db.value = value_347
        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_348)
        state._heap.poll()
        state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8.value = value_348
        value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_349)
        state._heap.poll()
        state.global_t2p_rt_core_ts_parseIntCache_15336____5e34ce00f5.value = value_349
        value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_350)
        state._heap.poll()
        state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6.value = value_350
        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_351)
        state._heap.poll()
        state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de.value = value_351
        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_352)
        state._heap.poll()
        state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0.value = value_352
        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_353)
        state._heap.poll()
        state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52.value = value_353
        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_354)
        state._heap.poll()
        state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5.value = value_354
        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_355)
        state._heap.poll()
        state.global_t2p_rt_core_ts_generatorFunctionPrototyp_5c24217f41.value = value_355
        value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_356)
        state._heap.poll()
        state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_2a6c2fef2d.value = value_356
        value_357 = unit_de618a50001c.fn_t2p_rt_core_ts_nextSymbolHash_16382___in_45284d625b(state)
        state.global_t2p_rt_core_ts_nextSymbolHash_16382____be7a0c4b8a.value = value_357
        value_358 = unit_51fda80c043a.fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a(state)
        _roots.operands[-1].append(value_358)
        state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.value = value_358
        value_359 = unit_8bbb157562b1.fn_t2p_rt_core_ts_enumerationNumberPrototyp_b6cf208e8f(state)
        _roots.operands[-1].append(value_359)
        state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288.value = value_359
        value_360 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationBooleanPrototy_4814fa5bf1(state)
        _roots.operands[-1].append(value_360)
        state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b.value = value_360
        value_361 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_indexedCollections_28171__8583dd449d(state)
        _roots.operands[-1].append(value_361)
        state.global_t2p_rt_core_ts_indexedCollections_28171__2c642165b1.value = value_361
        value_362 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsTypedArrayNames_53184___f58906d9a9(state)
        _roots.operands[-1].append(value_362)
        state.global_t2p_rt_core_ts_jsTypedArrayNames_53184___0170a8f6a2.value = value_362
        value_363 = unit_232313f05355.fn_t2p_rt_core_ts_arrayPrototype_64372___in_92ac1f3bd7(state)
        _roots.operands[-1].append(value_363)
        state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.value = value_363
        value_364 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_functionPrototype_66392___7c8f9d04e9(state)
        _roots.operands[-1].append(value_364)
        state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.value = value_364
        value_365 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_asyncFunctionPrototype_66_ac9d1c9f72(state)
        _roots.operands[-1].append(value_365)
        state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958.value = value_365
        value_366 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff(state)
        _roots.operands[-1].append(value_366)
        state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713.value = value_366
        value_367 = unit_8bbb157562b1.fn_t2p_rt_core_ts_moduleFunctionNames_71291_aa1cf32310(state)
        _roots.operands[-1].append(value_367)
        state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace.value = value_367
        value_368 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_moduleFunctionValues_7135_0bd4664ade(state)
        _roots.operands[-1].append(value_368)
        state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0.value = value_368
        value_369 = unit_de618a50001c.fn_t2p_rt_core_ts_compiledFunctionBodies_75_45b5bcda9f(state)
        _roots.operands[-1].append(value_369)
        state.global_t2p_rt_core_ts_compiledFunctionBodies_75_b8a1ab4f67.value = value_369
        value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348(state)
        _roots.operands[-1].append(value_370)
        state.global_t2p_rt_core_ts_scopeCompiler_76515____ff5d822d32.value = value_370
        value_371 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocators_83630____a0f1f33e64(state)
        _roots.operands[-1].append(value_371)
        state.global_t2p_rt_core_ts_nativeAllocators_83630____7cabd943c1.value = value_371
        value_372 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sourceDerivedClasses_8620_7798f92004(state)
        _roots.operands[-1].append(value_372)
        state.global_t2p_rt_core_ts_sourceDerivedClasses_8620_8b8f53a77c.value = value_372
        value_373 = unit_232313f05355.fn_t2p_rt_core_ts_errorPrototype_103797___i_1490d87235(state)
        _roots.operands[-1].append(value_373)
        state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b.value = value_373
        value_374 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sourceCallFrames_105378___68743097af(state)
        _roots.operands[-1].append(value_374)
        state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f.value = value_374
        value_375 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_errorStacks_106021___init_15e967c118(state)
        _roots.operands[-1].append(value_375)
        state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47.value = value_375
        value_376 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3(state)
        _roots.operands[-1].append(value_376)
        state.global_t2p_rt_core_ts_absentStack_106089____a2ffa7fadc.value = value_376
        value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_377)
        state._heap.poll()
        state.global_t2p_rt_core_ts_stackGetter_107438____fd6e5482e7.value = value_377
        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_378)
        state._heap.poll()
        state.global_t2p_rt_core_ts_stackSetter_107487____2094d6ff6c.value = value_378
        value_379 = unit_73e301235121.fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85(state)
        _roots.operands[-1].append(value_379)
        state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24.value = value_379
        value_380 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolRegistry_116243___i_735f440b03(state)
        _roots.operands[-1].append(value_380)
        state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b.value = value_380
        value_381 = unit_73e301235121.fn_t2p_rt_core_ts_wellKnownSymbols_116292___9ff3a246d8(state)
        _roots.operands[-1].append(value_381)
        state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22.value = value_381
        value_382 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea(state)
        _roots.operands[-1].append(value_382)
        state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.value = value_382
        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_383)
        state._heap.poll()
        state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3.value = value_383
        value_384 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc(state)
        _roots.operands[-1].append(value_384)
        state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71.value = value_384
        value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_385)
        state._heap.poll()
        state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4.value = value_385
        value_386 = unit_51fda80c043a.fn_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____b452763f29(state)
        state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____d20610b548.value = value_386
        value_387 = unit_73e301235121.fn_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__706a7f5f23(state)
        state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577.value = value_387
        value_388 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b(state)
        _roots.operands[-1].append(value_388)
        state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.value = value_388
        value_389 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_indexedText_162159___init_3314aa08a6(state)
        state.global_t2p_rt_core_ts_indexedText_162159____88cda5ca1b.value = value_389
        value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_indexedUnits_162180___ini_58daf0c713(state)
        _roots.operands[-1].append(value_390)
        state.global_t2p_rt_core_ts_indexedUnits_162180____4b96d94820.value = value_390
        value_391 = unit_978244ecfe9e.fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616(state)
        _roots.operands[-1].append(value_391)
        state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72.value = value_391
        value_392 = unit_51fda80c043a.fn_t2p_rt_core_ts_asciiCollation_180489___i_aea4be1b49(state)
        _roots.operands[-1].append(value_392)
        state.global_t2p_rt_core_ts_asciiCollation_180489____70758bbc8c.value = value_392
        value_393 = unit_de618a50001c.fn_t2p_rt_core_ts_uppercaseRows_189317___in_c9ef5f5a1a(state)
        _roots.operands[-1].append(value_393)
        state.global_t2p_rt_core_ts_uppercaseRows_189317____9307d9b5de.value = value_393
        value_394 = unit_8bbb157562b1.fn_t2p_rt_core_ts_lowercaseRows_189352___in_8b604b5715(state)
        _roots.operands[-1].append(value_394)
        state.global_t2p_rt_core_ts_lowercaseRows_189352____65617edaa4.value = value_394
        value_395 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_casedRanges_189385___init_5173c48d1a(state)
        _roots.operands[-1].append(value_395)
        state.global_t2p_rt_core_ts_casedRanges_189385____4bc2f5ae27.value = value_395
        value_396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ignorableRanges_189416____646f77f041(state)
        _roots.operands[-1].append(value_396)
        state.global_t2p_rt_core_ts_ignorableRanges_189416____0a468fbcbc.value = value_396
        value_397 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_joiningArrays_198200___in_906370a133(state)
        _roots.operands[-1].append(value_397)
        state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c.value = value_397
        value_398 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_sortMinGallop_215422___in_dce5bf8ada(state)
        state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015.value = value_398
        value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_399)
        state._heap.poll()
        state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf.value = value_399
        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_400)
        state._heap.poll()
        state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74.value = value_400
        value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_401)
        state._heap.poll()
        state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6.value = value_401
        value_402 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2(state)
        _roots.operands[-1].append(value_402)
        state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3.value = value_402
        value_403 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_271245_done___ini_2d86271716(state)
        state.global_t2p_rt_core_ts_t2p_top_271245_done____59c40b4114.value = value_403
        value_404 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd(state)
        state.global_t2p_rt_core_ts_t2p_top_271328_done____8605c83f30.value = value_404
        value_405 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_271386_done___ini_7a514ac971(state)
        state.global_t2p_rt_core_ts_t2p_top_271386_done____fba98fecf2.value = value_405
        value_406 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3(state)
        state.global_t2p_rt_core_ts_t2p_top_271515_done____e586013948.value = value_406
        value_407 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658(state)
        state.global_t2p_rt_core_ts_t2p_top_271689_done____e3fc089683.value = value_407
        value_408 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b(state)
        state.global_t2p_rt_core_ts_t2p_top_271778_done____27b9c08364.value = value_408
        value_409 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57(state)
        state.global_t2p_rt_core_ts_t2p_top_271868_done____dcd88fb78e.value = value_409
        value_410 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874(state)
        state.global_t2p_rt_core_ts_t2p_top_271971_done____99fb3bc2b0.value = value_410
        value_411 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_272077_done___ini_a388541da0(state)
        state.global_t2p_rt_core_ts_t2p_top_272077_done____f24bd84310.value = value_411
        value_412 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422(state)
        state.global_t2p_rt_core_ts_t2p_top_272180_done____0ba90f55b9.value = value_412
        value_413 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_272295_done___ini_298cc5b56e(state)
        state.global_t2p_rt_core_ts_t2p_top_272295_done____c9187211ea.value = value_413
        value_414 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_272379_done___ini_5c57a17a63(state)
        state.global_t2p_rt_core_ts_t2p_top_272379_done____86c0ec44d0.value = value_414
        value_415 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_272417_done___ini_d984d8425b(state)
        state.global_t2p_rt_core_ts_t2p_top_272417_done____0f9cdd919f.value = value_415
        value_416 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a(state)
        state.global_t2p_rt_core_ts_t2p_top_272469_done____92c8809c58.value = value_416
        value_417 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c(state)
        state.global_t2p_rt_core_ts_t2p_top_272569_done____e7d327660f.value = value_417
        value_418 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13(state)
        state.global_t2p_rt_core_ts_t2p_top_272612_done____7d7c5f3e82.value = value_418
        value_419 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b(state)
        state.global_t2p_rt_core_ts_t2p_top_272653_done____e43316dfbc.value = value_419
        value_420 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31(state)
        state.global_t2p_rt_core_ts_t2p_top_272702_done____ce93dfcf5d.value = value_420
        value_421 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53(state)
        state.global_t2p_rt_core_ts_t2p_top_272747_done____2ca6c0f578.value = value_421
        value_422 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa(state)
        state.global_t2p_rt_core_ts_t2p_top_272796_done____d4a9eccc64.value = value_422
        value_423 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2(state)
        state.global_t2p_rt_core_ts_t2p_top_272839_done____cc9219850f.value = value_423
        value_424 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3(state)
        state.global_t2p_rt_core_ts_t2p_top_272890_done____2d8d0db651.value = value_424
        value_425 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315(state)
        state.global_t2p_rt_core_ts_t2p_top_272931_done____5615f3dd9d.value = value_425
        value_426 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_272978_done___ini_6b737f1361(state)
        state.global_t2p_rt_core_ts_t2p_top_272978_done____5c83a6f81c.value = value_426
        value_427 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298(state)
        state.global_t2p_rt_core_ts_t2p_top_273021_done____5b2eb97d6d.value = value_427
        value_428 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4(state)
        state.global_t2p_rt_core_ts_t2p_top_273070_done____6d884d4e9e.value = value_428
        value_429 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a(state)
        state.global_t2p_rt_core_ts_t2p_top_273119_done____a0a51f3af0.value = value_429
        value_430 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244(state)
        state.global_t2p_rt_core_ts_t2p_top_273162_done____698707d375.value = value_430
        value_431 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377(state)
        state.global_t2p_rt_core_ts_t2p_top_273207_done____5d001b7d9f.value = value_431
        value_432 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5(state)
        state.global_t2p_rt_core_ts_t2p_top_273250_done____baba4b0d68.value = value_432
        value_433 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_273303_done___ini_f17bd14ad7(state)
        state.global_t2p_rt_core_ts_t2p_top_273303_done____63e668badb.value = value_433
        value_434 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326(state)
        state.global_t2p_rt_core_ts_t2p_top_273354_done____3086eeb559.value = value_434
        value_435 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984(state)
        state.global_t2p_rt_core_ts_t2p_top_273415_done____f0b0fc65d7.value = value_435
        value_436 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5(state)
        state.global_t2p_rt_core_ts_t2p_top_273472_done____2006faab3e.value = value_436
        value_437 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_273523_done___ini_56060b2338(state)
        state.global_t2p_rt_core_ts_t2p_top_273523_done____b47a48db09.value = value_437
        value_438 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273572_done___ini_327301272b(state)
        state.global_t2p_rt_core_ts_t2p_top_273572_done____f8232ab964.value = value_438
        value_439 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1(state)
        state.global_t2p_rt_core_ts_t2p_top_273617_done____628cdff494.value = value_439
        value_440 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273664_done___ini_b308856683(state)
        state.global_t2p_rt_core_ts_t2p_top_273664_done____95ee8dc526.value = value_440
        value_441 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_273711_done___ini_33e245655d(state)
        state.global_t2p_rt_core_ts_t2p_top_273711_done____69d0c1b329.value = value_441
        value_442 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e(state)
        state.global_t2p_rt_core_ts_t2p_top_273758_done____635ad32195.value = value_442
        value_443 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53(state)
        state.global_t2p_rt_core_ts_t2p_top_273855_done____acb4187eec.value = value_443
        value_444 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf(state)
        state.global_t2p_rt_core_ts_t2p_top_273970_done____03d1ec02bc.value = value_444
        value_445 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30(state)
        state.global_t2p_rt_core_ts_t2p_top_274079_done____761e1510f3.value = value_445
        value_446 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720(state)
        state.global_t2p_rt_core_ts_t2p_top_274128_done____b1fa4c351d.value = value_446
        value_447 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e(state)
        state.global_t2p_rt_core_ts_t2p_top_274185_done____5c6ac87362.value = value_447
        value_448 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3(state)
        state.global_t2p_rt_core_ts_t2p_top_274244_done____8e08d4c095.value = value_448
        value_449 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c(state)
        state.global_t2p_rt_core_ts_t2p_top_274285_done____11b7529ff5.value = value_449
        value_450 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df(state)
        state.global_t2p_rt_core_ts_t2p_top_274336_done____2baa28fae8.value = value_450
        value_451 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c(state)
        state.global_t2p_rt_core_ts_t2p_top_274395_done____d4eb0d5d97.value = value_451
        value_452 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877(state)
        state.global_t2p_rt_core_ts_t2p_top_274448_done____ce8b34c20c.value = value_452
        value_453 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48(state)
        state.global_t2p_rt_core_ts_t2p_top_274505_done____cce5be36ea.value = value_453
        value_454 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274558_done___ini_7a73489218(state)
        state.global_t2p_rt_core_ts_t2p_top_274558_done____177047d541.value = value_454
        value_455 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83(state)
        state.global_t2p_rt_core_ts_t2p_top_274605_done____65a81e17f6.value = value_455
        value_456 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_274660_done___ini_1d91b99b43(state)
        state.global_t2p_rt_core_ts_t2p_top_274660_done____f811c513c2.value = value_456
        value_457 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f(state)
        state.global_t2p_rt_core_ts_t2p_top_274709_done____74dedd1673.value = value_457
        value_458 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99(state)
        state.global_t2p_rt_core_ts_t2p_top_274754_done____6f015d685b.value = value_458
        value_459 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618(state)
        state.global_t2p_rt_core_ts_t2p_top_274809_done____7418067368.value = value_459
        value_460 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_274860_done___ini_8056ec194b(state)
        state.global_t2p_rt_core_ts_t2p_top_274860_done____b3ddc11d6d.value = value_460
        value_461 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2(state)
        state.global_t2p_rt_core_ts_t2p_top_274914_done____742ffb18e0.value = value_461
        value_462 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274967_done___ini_b3f497d2ad(state)
        state.global_t2p_rt_core_ts_t2p_top_274967_done____82d532637c.value = value_462
        value_463 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3(state)
        state.global_t2p_rt_core_ts_t2p_top_275020_done____6d36263ded.value = value_463
        value_464 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11(state)
        state.global_t2p_rt_core_ts_t2p_top_275069_done____79958cd786.value = value_464
        value_465 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b(state)
        state.global_t2p_rt_core_ts_t2p_top_275118_done____79b534d6b3.value = value_465
        value_466 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_275167_done___ini_38e5faba6a(state)
        state.global_t2p_rt_core_ts_t2p_top_275167_done____850b6426fe.value = value_466
        value_467 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81(state)
        state.global_t2p_rt_core_ts_t2p_top_275214_done____22a26cf6e6.value = value_467
        value_468 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275265_done___ini_ce01d46053(state)
        state.global_t2p_rt_core_ts_t2p_top_275265_done____506773cd0d.value = value_468
        value_469 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033(state)
        state.global_t2p_rt_core_ts_t2p_top_275322_done____e7aa116c2e.value = value_469
        value_470 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275369_done___ini_a6d7bff43a(state)
        state.global_t2p_rt_core_ts_t2p_top_275369_done____2a36cae8f2.value = value_470
        value_471 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47(state)
        state.global_t2p_rt_core_ts_t2p_top_275422_done____bd69313cf8.value = value_471
        value_472 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b(state)
        state.global_t2p_rt_core_ts_t2p_top_275471_done____3ea240485f.value = value_472
        value_473 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a(state)
        state.global_t2p_rt_core_ts_t2p_top_275534_done____68e11dc320.value = value_473
        value_474 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6(state)
        state.global_t2p_rt_core_ts_t2p_top_275589_done____ede3922d57.value = value_474
        value_475 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff(state)
        state.global_t2p_rt_core_ts_t2p_top_275650_done____588740802a.value = value_475
        value_476 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9(state)
        state.global_t2p_rt_core_ts_t2p_top_275711_done____1186034d26.value = value_476
        value_477 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275770_done___ini_20a84c6732(state)
        state.global_t2p_rt_core_ts_t2p_top_275770_done____e49902c7fd.value = value_477
        value_478 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a(state)
        state.global_t2p_rt_core_ts_t2p_top_275829_done____4d6467759e.value = value_478
        value_479 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c(state)
        state.global_t2p_rt_core_ts_t2p_top_275900_done____3e0d7140f9.value = value_479
        value_480 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275971_done___ini_cd044a0454(state)
        state.global_t2p_rt_core_ts_t2p_top_275971_done____13c0f9b19a.value = value_480
        value_481 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd(state)
        state.global_t2p_rt_core_ts_t2p_top_276024_done____eb3464e43b.value = value_481
        value_482 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_276076_done___ini_0d01b84d79(state)
        state.global_t2p_rt_core_ts_t2p_top_276076_done____31a7d96812.value = value_482
        value_483 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249(state)
        state.global_t2p_rt_core_ts_t2p_top_276127_done____d425e110cf.value = value_483
        value_484 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f(state)
        state.global_t2p_rt_core_ts_t2p_top_276336_done____11dde1e0fb.value = value_484
        value_485 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129(state)
        state.global_t2p_rt_core_ts_t2p_top_276416_done____3103fd7fe3.value = value_485
        value_486 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_276494_done___ini_39e402ec49(state)
        state.global_t2p_rt_core_ts_t2p_top_276494_done____6f7be826d0.value = value_486
        value_487 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420(state)
        state.global_t2p_rt_core_ts_t2p_top_276511_done____8a0fd655dd.value = value_487
        value_488 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayIteratorPrototype_27_1c35b7ab0f(state)
        _roots.operands[-1].append(value_488)
        state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8.value = value_488
        value_489 = unit_51fda80c043a.fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7(state)
        _roots.operands[-1].append(value_489)
        state.global_t2p_rt_core_ts_stringIteratorPrototype_2_1409278f90.value = value_489
        value_490 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711(state)
        _roots.operands[-1].append(value_490)
        state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1.value = value_490
        value_491 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8(state)
        _roots.operands[-1].append(value_491)
        state.global_t2p_rt_core_ts_setIteratorPrototype_2769_1f39d48c7e.value = value_491
        value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_492)
        state._heap.poll()
        state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d.value = value_492
        value_493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_493)
        state._heap.poll()
        state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794.value = value_493
        value_494 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakRefTargets_294036___i_947c571e14(state)
        _roots.operands[-1].append(value_494)
        state.global_t2p_rt_core_ts_weakRefTargets_294036____7059116e4b.value = value_494
        value_495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_495)
        state._heap.poll()
        state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a.value = value_495
        value_496 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_nextCollectionHash_303859_909d4de066(state)
        state.global_t2p_rt_core_ts_nextCollectionHash_303859_499d2aee53.value = value_496
        value_497 = unit_232313f05355.fn_t2p_rt_core_ts_realmJobs_404568___initia_543dbc3186(state)
        _roots.operands[-1].append(value_497)
        state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7.value = value_497
        value_498 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_realmJobCursor_404596___i_e9a6de5430(state)
        state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb.value = value_498
        value_499 = unit_8bbb157562b1.fn_t2p_rt_core_ts_realmJobsRunning_404619___3d6f8de2d3(state)
        state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed.value = value_499
        value_500 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_realmJobFinalizers_404650_51b8e44f86(state)
        _roots.operands[-1].append(value_500)
        state.global_t2p_rt_core_ts_realmJobFinalizers_404650_f745d10765.value = value_500
        value_501 = unit_51fda80c043a.fn_t2p_rt_core_ts_realmEntryChecks_404689___0a07947b73(state)
        _roots.operands[-1].append(value_501)
        state.global_t2p_rt_core_ts_realmEntryChecks_404689___7b8ae8923f.value = value_501
        value_502 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7(state)
        _roots.operands[-1].append(value_502)
        state.global_t2p_rt_core_ts_realmExit_404749____fc236f4270.value = value_502
        value_503 = unit_978244ecfe9e.fn_t2p_rt_core_ts_realmExitInstalled_404786_6b46562c4e(state)
        state.global_t2p_rt_core_ts_realmExitInstalled_404786_c7b32c367b.value = value_503
        value_504 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b(state)
        _roots.operands[-1].append(value_504)
        state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c.value = value_504
        value_505 = unit_eb829ee37b31.fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3(state)
        _roots.operands[-1].append(value_505)
        state.global_t2p_rt_core_ts_realmHostRelease_404893___1f7f74d884.value = value_505
        value_506 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_realmHostInstalled_404937_808381be74(state)
        state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c.value = value_506
        value_507 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e(state)
        state.global_t2p_rt_core_ts_t2p_top_408295_done____053a42b368.value = value_507
        value_508 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712(state)
        state.global_t2p_rt_core_ts_t2p_top_408467_done____7f2333f395.value = value_508
        value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4(state)
        state.global_t2p_rt_core_ts_t2p_top_408485_done____0cdf48698e.value = value_509
        value_510 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b(state)
        state.global_t2p_rt_core_ts_t2p_top_408502_done____0ed49d285f.value = value_510
        value_511 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_408565_done___ini_ed35b0d9b4(state)
        state.global_t2p_rt_core_ts_t2p_top_408565_done____d7f98b3522.value = value_511
        value_512 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a(state)
        state.global_t2p_rt_core_ts_t2p_top_408632_done____4cb4e6ad5c.value = value_512
        value_513 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839(state)
        state.global_t2p_rt_core_ts_t2p_top_408669_done____e9eaedc909.value = value_513
        value_514 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_408730_done___ini_406a7538be(state)
        state.global_t2p_rt_core_ts_t2p_top_408730_done____a6e3cd512c.value = value_514
        value_515 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b(state)
        state.global_t2p_rt_core_ts_t2p_top_408793_done____42cd63a01a.value = value_515
        value_516 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3(state)
        state.global_t2p_rt_core_ts_t2p_top_408857_done____23f3d71f92.value = value_516
        value_517 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d(state)
        state.global_t2p_rt_core_ts_t2p_top_408919_done____e4a736aef8.value = value_517
        value_518 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7(state)
        state.global_t2p_rt_core_ts_t2p_top_409038_done____8c07857251.value = value_518
        value_519 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_409112_done___ini_2fc1b179b0(state)
        state.global_t2p_rt_core_ts_t2p_top_409112_done____e4acf39b0b.value = value_519
        value_520 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_409189_done___ini_8333f2b40c(state)
        state.global_t2p_rt_core_ts_t2p_top_409189_done____f79388fbba.value = value_520
        value_521 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc(state)
        state.global_t2p_rt_core_ts_t2p_top_409250_done____ba1a456420.value = value_521
        value_522 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503(state)
        state.global_t2p_rt_core_ts_t2p_top_409289_done____2cc3a17ded.value = value_522
        value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_523)
        state._heap.poll()
        state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.value = value_523
        value_524 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_hostPromiseProperties__c6b8fe36ab(state)
        _roots.operands[-1].append(value_524)
        state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804.value = value_524
        value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_525)
        state._heap.poll()
        state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71.value = value_525
        value_526 = unit_8a73b480b428.fn_t2p_rt_promise_ts_rejectedPromises_1518__a10259fbe0(state)
        _roots.operands[-1].append(value_526)
        state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.value = value_526
        value_527 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_promisePrototype_1557__fc2f6d6cb0(state)
        _roots.operands[-1].append(value_527)
        state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.value = value_527
        value_528 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_t2p_top_1652_done___in_d7177353cb(state)
        state.global_t2p_rt_promise_ts_t2p_top_1652_done____6524aab229.value = value_528
        value_529 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150(state)
        state.global_t2p_rt_promise_ts_t2p_top_24917_done____d2beb3a27a.value = value_529
        value_530 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_SUSPENDED_STAR_a9dbcb2342(state)
        state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.value = value_530
        value_531 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_SUSPENDED_YIEL_d9701015cf(state)
        state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3.value = value_531
        value_532 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_EXECUTING_1260_6087557f2f(state)
        state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc.value = value_532
        value_533 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_DRAINING_1275__73c1b65f0c(state)
        state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b.value = value_533
        value_534 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_COMPLETED_1289_5433d77b4e(state)
        state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.value = value_534
        value_535 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_NORMAL_1350____1b9acdfdcd(state)
        state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.value = value_535
        value_536 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_RETURN_1362____d1dd8e5f5f(state)
        state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.value = value_536
        value_537 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_THROW_1374___i_a2f8981b78(state)
        state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.value = value_537
        value_538 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_byObject_2345__9fb461842a(state)
        _roots.operands[-1].append(value_538)
        state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47.value = value_538
        value_539 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_byFrame_2424___2c98f43039(state)
        _roots.operands[-1].append(value_539)
        state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463.value = value_539
        value_540 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_missingState_2_37fef38a18(state)
        _roots.operands[-1].append(value_540)
        state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2.value = value_540
        value_541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_541)
        state._heap.poll()
        state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.value = value_541
        value_542 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_542)
        state._heap.poll()
        state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.value = value_542
        value_543 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_environmentChange_3e7a538461(state)
        _roots.operands[-1].append(value_543)
        state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.value = value_543
        value_544 = unit_fa6768f26563.fn_t2p_rt_module_ts_evaluating_1539___initi_921eece31b(state)
        state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = value_544
        value_545 = unit_fa6768f26563.fn_t2p_rt_module_ts_entrySelected_1560___in_de95dd3223(state)
        state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1.value = value_545
        value_546 = unit_fa6768f26563.fn_t2p_rt_module_ts_nextAsyncOrder_1584___i_7a70e4396d(state)
        state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47.value = value_546
        value_547 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_sources_2224____c078b024db(state)
        _roots.operands[-1].append(value_547)
        state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09.value = value_547
        value_548 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_sourceIndexes_2_41cab91afd(state)
        _roots.operands[-1].append(value_548)
        state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109.value = value_548
        value_549 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_linking_2315____2300d526ca(state)
        state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a.value = value_549
        value_550 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a(state)
        _roots.operands[-1].append(value_550)
        state.global_t2p_rt_message_clone_ts_mapPrototype_885_e44c8af49e.value = value_550
        value_551 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16(state)
        _roots.operands[-1].append(value_551)
        state.global_t2p_rt_message_clone_ts_setPrototype_890_fe35d4546f.value = value_551
        value_552 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933(state)
        _roots.operands[-1].append(value_552)
        state.global_t2p_rt_message_clone_ts_weakMapConstruct_759e0f06c3.value = value_552
        value_553 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77(state)
        _roots.operands[-1].append(value_553)
        state.global_t2p_rt_message_clone_ts_weakSetConstruct_8964eccd56.value = value_553
        value_554 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4(state)
        _roots.operands[-1].append(value_554)
        state.global_t2p_rt_message_clone_ts_weakMapPrototype_4f1e1afbd2.value = value_554
        value_555 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5(state)
        _roots.operands[-1].append(value_555)
        state.global_t2p_rt_message_clone_ts_weakSetPrototype_083d7cdcfb.value = value_555
        value_556 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee(state)
        _roots.operands[-1].append(value_556)
        state.global_t2p_rt_message_clone_ts_baseToString_917_98aa3e5e4a.value = value_556
        value_557 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_driving_1174___ini_baa7f56c1f(state)
        state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = value_557
        value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_558)
        state._heap.poll()
        state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1.value = value_558
        value_559 = unit_be57b8cdc201.fn_t2p_rt_json_ts_hexDigits_10612___initial_a233114116(state)
        state.global_t2p_rt_json_ts_hexDigits_10612____1579b10a8b.value = value_559
        value_560 = unit_f957848ece40.fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb(state)
        _roots.operands[-1].append(value_560)
        state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8.value = value_560
        value_561 = unit_9740c4ec9700.fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645(state)
        _roots.operands[-1].append(value_561)
        state.global_t2p_rt_uri_component_ts_binding_209____d633017feb.value = value_561
        value_562 = unit_9740c4ec9700.fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679(state)
        _roots.operands[-1].append(value_562)
        state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad.value = value_562
        value_563 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_563)
        state._heap.poll()
        state.global_t2p_rt_regexp_ts_regExpGlobalCache_1756__14bc3b6641.value = value_563
        value_564 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd(state)
        _roots.operands[-1].append(value_564)
        state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.value = value_564
        value_565 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c(state)
        _roots.operands[-1].append(value_565)
        state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae.value = value_565
        value_566 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e(state)
        state.global_t2p_rt_regexp_ts_t2p_top_2037_done____1b89f20c61.value = value_566
        value_567 = unit_5229676a188f.fn_t2p_rt_regexp_ts_compiledSources_2105____38235ff84a(state)
        _roots.operands[-1].append(value_567)
        state.global_t2p_rt_regexp_ts_compiledSources_2105____164e9ca691.value = value_567
        value_568 = unit_efc399a19347.fn_t2p_rt_regexp_ts_compiledPrograms_2143___d75e4bf98c(state)
        _roots.operands[-1].append(value_568)
        state.global_t2p_rt_regexp_ts_compiledPrograms_2143___ac8a41d80b.value = value_568
        value_569 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_compiledFlags_2188___in_cc29effa3a(state)
        _roots.operands[-1].append(value_569)
        state.global_t2p_rt_regexp_ts_compiledFlags_2188____5508a645fa.value = value_569
        value_570 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_unicodeFoldRows_2223____ac6cd7f36b(state)
        _roots.operands[-1].append(value_570)
        state.global_t2p_rt_regexp_ts_unicodeFoldRows_2223____4f2c1defe6.value = value_570
        value_571 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_legacyFoldRows_2260___i_ba265547d0(state)
        _roots.operands[-1].append(value_571)
        state.global_t2p_rt_regexp_ts_legacyFoldRows_2260____875a4c1b03.value = value_571
        value_572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_572)
        state._heap.poll()
        state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718.value = value_572
        value_573 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68170_done____41295eaa73.value = value_573
        value_574 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68233_done____6cd9af4ebb.value = value_574
        value_575 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68301_done____39efbc9569.value = value_575
        value_576 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_t2p_top_68400_done___in_f752ec3871(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68400_done____2cef7f5b50.value = value_576
        value_577 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_68511_done___in_245597cacc(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68511_done____849e54a6ab.value = value_577
        value_578 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_68632_done___in_53f57f81fd(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68632_done____7ea1080221.value = value_578
        value_579 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68750_done____e5a561e321.value = value_579
        value_580 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b(state)
        state.global_t2p_rt_regexp_ts_t2p_top_68877_done____836423376e.value = value_580
        value_581 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862(state)
        state.global_t2p_rt_regexp_ts_t2p_top_69012_done____1460f29f9e.value = value_581
        value_582 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_69145_done___in_954eb2daa1(state)
        state.global_t2p_rt_regexp_ts_t2p_top_69145_done____0b2a4b665d.value = value_582
        value_583 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5(state)
        state.global_t2p_rt_regexp_ts_t2p_top_69272_done____fcc42ed057.value = value_583
        value_584 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada(state)
        state.global_t2p_rt_regexp_ts_t2p_top_69401_done____4e992b57a7.value = value_584
        value_585 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e(state)
        state.global_t2p_rt_regexp_ts_t2p_top_69529_done____937531f32d.value = value_585
        value_586 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7(state)
        state.global_t2p_rt_regexp_ts_t2p_top_69664_done____8c6cf95c94.value = value_586
        value_587 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00(state)
        state.global_t2p_rt_regexp_ts_t2p_top_69802_done____603c5fd6d8.value = value_587
        value_588 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd(state)
        state.global_t2p_rt_regexp_ts_t2p_top_69917_done____6e4a4d6a7f.value = value_588
        value_589 = unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99(state)
        state.global_t2p_rt_regexp_ts_t2p_top_70052_done____07a41f107b.value = value_589
        value_590 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b(state)
        state.global_t2p_rt_regexp_ts_t2p_top_70191_done____1c4f4f5545.value = value_590
        value_591 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674(state)
        state.global_t2p_rt_regexp_ts_t2p_top_70339_done____8c983f9bb9.value = value_591
        value_592 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc(state)
        state.global_t2p_rt_regexp_ts_t2p_top_70484_done____5de444fad8.value = value_592
        value_593 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e(state)
        state.global_t2p_rt_regexp_ts_t2p_top_70626_done____fa3782bb69.value = value_593
        value_594 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd(state)
        state.global_t2p_rt_regexp_ts_t2p_top_70765_done____644ab5cc95.value = value_594
        value_595 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e(state)
        state.global_t2p_rt_regexp_ts_t2p_top_70828_done____e274f5c258.value = value_595
        value_596 = unit_a15cf9477fc1.fn_t2p_rt_intl_time_zones_ts_intlTimeZones__41fa1bdde5(state)
        _roots.operands[-1].append(value_596)
        state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4.value = value_596
        value_597 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_zones_12_537724d9ef(state)
        _roots.operands[-1].append(value_597)
        state.global_t2p_rt_intl_date_time_format_ts_zones_12_96eee09797.value = value_597
        value_598 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413(state)
        _roots.operands[-1].append(value_598)
        state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.value = value_598
        value_599 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e(state)
        _roots.operands[-1].append(value_599)
        state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f.value = value_599
        value_600 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe(state)
        _roots.operands[-1].append(value_600)
        state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea.value = value_600
        value_601 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_monthStarts_1162___i_4056c04c43(state)
        _roots.operands[-1].append(value_601)
        state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be.value = value_601
        value_602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_602)
        state._heap.poll()
        state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.value = value_602
        value_603 = unit_e5eebd9d5d41.fn_t2p_rt_date_ts_weekdays_5208___initializ_35313facf0(state)
        _roots.operands[-1].append(value_603)
        state.global_t2p_rt_date_ts_weekdays_5208____91c2a1f733.value = value_603
        value_604 = unit_e5eebd9d5d41.fn_t2p_rt_date_ts_months_5279___initializer_893c2e6ccc(state)
        _roots.operands[-1].append(value_604)
        state.global_t2p_rt_date_ts_months_5279____d7548975c8.value = value_604
        value_605 = unit_2c61c2303840.fn_t2p_rt_grapheme_break_table_ts_graphemeR_1a55ce4cd3(state)
        _roots.operands[-1].append(value_605)
        state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b.value = value_605
        value_606 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261(state)
        _roots.operands[-1].append(value_606)
        state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6.value = value_606
        value_607 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45(state)
        _roots.operands[-1].append(value_607)
        state.global_t2p_rt_intl_segmenter_ts_ended_1667____6b6ad0e158.value = value_607
        value_608 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_segmenters_1715_b2c57087a9(state)
        _roots.operands[-1].append(value_608)
        state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162.value = value_608
        value_609 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_segmented_1780__f1e439c6e4(state)
        _roots.operands[-1].append(value_609)
        state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.value = value_609
        value_610 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_iterations_1846_fd111c2861(state)
        _roots.operands[-1].append(value_610)
        state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86.value = value_610
        value_611 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d(state)
        _roots.operands[-1].append(value_611)
        state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02.value = value_611
        value_612 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219(state)
        _roots.operands[-1].append(value_612)
        state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8.value = value_612
        value_613 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_CR_2168___initi_6eb73a3c24(state)
        state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6.value = value_613
        value_614 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_LF_2173___initi_f5966b33f4(state)
        state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61.value = value_614
        value_615 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_CONTROL_2178____d28cc0e2ae(state)
        state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5.value = value_615
        value_616 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_EXTEND_2188___i_7001d4e82c(state)
        state.global_t2p_rt_intl_segmenter_ts_EXTEND_2188____0424650c33.value = value_616
        value_617 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_5c66b0ba41(state)
        state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3.value = value_617
        value_618 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_LINKER_2215___i_b1a22b62ce(state)
        state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87.value = value_618
        value_619 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_ZWJ_2224___init_f74ba4c8a5(state)
        state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c.value = value_619
        value_620 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_REGIONAL_2230___d0798962cd(state)
        state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.value = value_620
        value_621 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_PREPEND_2241____d0bc8ed0f7(state)
        state.global_t2p_rt_intl_segmenter_ts_PREPEND_2241____b6e7926486.value = value_621
        value_622 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_SPACING_2251____bac55226e3(state)
        state.global_t2p_rt_intl_segmenter_ts_SPACING_2251____d68a4b569d.value = value_622
        value_623 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___381e924d76(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983.value = value_623
        value_624 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___0d2761bcb3(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800.value = value_624
        value_625 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___c26925510d(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1.value = value_625
        value_626 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__305153bf55(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf.value = value_626
        value_627 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_bce7b5182c(state)
        state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c.value = value_627
        value_628 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_2d37ed8c19(state)
        state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488.value = value_628
        value_629 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_CONSONANT_2341__57b1662bd2(state)
        state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994.value = value_629
        value_630 = unit_6b6e53409227.fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c(state)
        _roots.operands[-1].append(value_630)
        state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.value = value_630
        value_631 = unit_1165fc0d5f66.fn_t2p_rt_decorators_ts_decorations_1597____7ff8cc77d2(state)
        _roots.operands[-1].append(value_631)
        state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597.value = value_631
        value_632 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_running_1776___initi_82935e23da(state)
        _roots.operands[-1].append(value_632)
        state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.value = value_632
        value_633 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_states_2169___initia_5592357fe3(state)
        _roots.operands[-1].append(value_633)
        state.global_t2p_rt_generator_ts_states_2169____fb8c907eca.value = value_633
        value_634 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_missingState_2241____71807e0499(state)
        _roots.operands[-1].append(value_634)
        state.global_t2p_rt_generator_ts_missingState_2241____a4f5444e10.value = value_634
        value_635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        _roots.operands[-1].append(value_635)
        state._heap.poll()
        state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.value = value_635
        value_636 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_entityNames_553___initiali_935751f928(state)
        _roots.operands[-1].append(value_636)
        state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e.value = value_636
        value_637 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_entityValues_2764___initia_9f59772407(state)
        _roots.operands[-1].append(value_637)
        state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484.value = value_637
        value_638 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_receivers_911___4ac2d11858(state)
        _roots.operands[-1].append(value_638)
        state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707.value = value_638
        value_639 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_missing_976___i_feb8634a54(state)
        _roots.operands[-1].append(value_639)
        state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3.value = value_639
        value_640 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_classFieldKeys__abd93fbe23(state)
        _roots.operands[-1].append(value_640)
        state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246.value = value_640
        value_641 = unit_52c46920150d.fn_t2p_rt_portable_uuid_v4___uuid_pool___in_c26b8c47b4(state)
        _roots.operands[-1].append(value_641)
        state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6.value = value_641
        value_642 = unit_52c46920150d.fn_t2p_rt_portable_uuid_v4___uuid_batch___i_9c06317cca(state)
        state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68.value = value_642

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
