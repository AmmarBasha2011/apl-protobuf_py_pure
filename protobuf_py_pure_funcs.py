"""مولّد تلقائياً — مكتبة protobuf_py_pure لـ APL.

مكتبة protobuf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية protobuf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROTOBUF_PY_PURE_FUNCS = {
    "بروتوبوف_تكستب_ميساج_إلى_نص": "protobuf.txtpb.message_to_text",
    "بروتوبوف_تكستب_ميساج_فروم_نص": "protobuf.txtpb.message_from_text",
    "بروتوبوف_وكت_جوجل_بروتوبوف_أي_ب_أي": "protobuf.wkt.google.protobuf.any_pb.Any",
    "بروتوبوف_وكت_جوجل_بروتوبوف_أي_ب_ديسك": "protobuf.wkt.google.protobuf.any_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ابي_ب_ابي": "protobuf.wkt.google.protobuf.api_pb.Api",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ابي_ب_ديسك": "protobuf.wkt.google.protobuf.api_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ابي_ب_ميثود": "protobuf.wkt.google.protobuf.api_pb.Method",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ابي_ب_ميكسين": "protobuf.wkt.google.protobuf.api_pb.Mixin",
    "بروتوبوف_وكت_جوجل_بروتوبوف_تيميستامب_ب_تيميستامب": "protobuf.wkt.google.protobuf.timestamp_pb.Timestamp",
    "بروتوبوف_وكت_جوجل_بروتوبوف_تيميستامب_ب_ديسك": "protobuf.wkt.google.protobuf.timestamp_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جافا_فيتوريس_ب_جافا_فيتوريس": "protobuf.wkt.google.protobuf.java_features_pb.JavaFeatures",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جافا_فيتوريس_ب_ديسك": "protobuf.wkt.google.protobuf.java_features_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جسون_خيارات_ب_ديسك": "protobuf.wkt.google.protobuf.json_options_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جسون_ينومفالوي_خيارات_ب_جسون_ينوم_قيمة_خيارات": "protobuf.wkt.google.protobuf.json_enumvalue_options_pb.JsonEnumValueOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جسون_ينومفالوي_خيارات_ب_ديسك": "protobuf.wkt.google.protobuf.json_enumvalue_options_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جو_فيتوريس_ب_جو_فيتوريس": "protobuf.wkt.google.protobuf.go_features_pb.GoFeatures",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جو_فيتوريس_ب_ديسك": "protobuf.wkt.google.protobuf.go_features_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_دوراتيون_ب_دوراتيون": "protobuf.wkt.google.protobuf.duration_pb.Duration",
    "بروتوبوف_وكت_جوجل_بروتوبوف_دوراتيون_ب_ديسك": "protobuf.wkt.google.protobuf.duration_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_جينيراتيد_كود_معلومات": "protobuf.wkt.google.protobuf.descriptor_pb.GeneratedCodeInfo",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ديسك": "protobuf.wkt.google.protobuf.descriptor_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ديسكريبتور_بروتو": "protobuf.wkt.google.protobuf.descriptor_pb.DescriptorProto",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ساورك_كود_معلومات": "protobuf.wkt.google.protobuf.descriptor_pb.SourceCodeInfo",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_سيرفيك_خيارات": "protobuf.wkt.google.protobuf.descriptor_pb.ServiceOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_سيرفيك_ديسكريبتور_بروتو": "protobuf.wkt.google.protobuf.descriptor_pb.ServiceDescriptorProto",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_سيمبول_فيسيبيليتي": "protobuf.wkt.google.protobuf.descriptor_pb.SymbolVisibility",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_فيتور_ضبط": "protobuf.wkt.google.protobuf.descriptor_pb.FeatureSet",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_فيتور_ضبط_ديفاولتس": "protobuf.wkt.google.protobuf.descriptor_pb.FeatureSetDefaults",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_فيلد_خيارات": "protobuf.wkt.google.protobuf.descriptor_pb.FieldOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_فيلد_ديسكريبتور_بروتو": "protobuf.wkt.google.protobuf.descriptor_pb.FieldDescriptorProto",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ملف_خيارات": "protobuf.wkt.google.protobuf.descriptor_pb.FileOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ملف_ديسكريبتور_بروتو": "protobuf.wkt.google.protobuf.descriptor_pb.FileDescriptorProto",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ملف_ديسكريبتور_ضبط": "protobuf.wkt.google.protobuf.descriptor_pb.FileDescriptorSet",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ميثود_خيارات": "protobuf.wkt.google.protobuf.descriptor_pb.MethodOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ميثود_ديسكريبتور_بروتو": "protobuf.wkt.google.protobuf.descriptor_pb.MethodDescriptorProto",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ميساج_خيارات": "protobuf.wkt.google.protobuf.descriptor_pb.MessageOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ونينتيربريتيد_خيار": "protobuf.wkt.google.protobuf.descriptor_pb.UninterpretedOption",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ونيوف_خيارات": "protobuf.wkt.google.protobuf.descriptor_pb.OneofOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ونيوف_ديسكريبتور_بروتو": "protobuf.wkt.google.protobuf.descriptor_pb.OneofDescriptorProto",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون": "protobuf.wkt.google.protobuf.descriptor_pb.Edition",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يكستينسيون_مدى_خيارات": "protobuf.wkt.google.protobuf.descriptor_pb.ExtensionRangeOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ينوم_خيارات": "protobuf.wkt.google.protobuf.descriptor_pb.EnumOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ينوم_ديسكريبتور_بروتو": "protobuf.wkt.google.protobuf.descriptor_pb.EnumDescriptorProto",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ينوم_قيمة_خيارات": "protobuf.wkt.google.protobuf.descriptor_pb.EnumValueOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_ينوم_قيمة_ديسكريبتور_بروتو": "protobuf.wkt.google.protobuf.descriptor_pb.EnumValueDescriptorProto",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ساورك_كونتيكست_ب_ديسك": "protobuf.wkt.google.protobuf.source_context_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ساورك_كونتيكست_ب_ساورك_كونتيكست": "protobuf.wkt.google.protobuf.source_context_pb.SourceContext",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ستروكت_ب_ديسك": "protobuf.wkt.google.protobuf.struct_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ستروكت_ب_ستروكت": "protobuf.wkt.google.protobuf.struct_pb.Struct",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ستروكت_ب_قائمة_قيمة": "protobuf.wkt.google.protobuf.struct_pb.ListValue",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ستروكت_ب_قيمة": "protobuf.wkt.google.protobuf.struct_pb.Value",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ستروكت_ب_نول_قيمة": "protobuf.wkt.google.protobuf.struct_pb.NullValue",
    "بروتوبوف_وكت_جوجل_بروتوبوف_فيلد_ماسك_ب_ديسك": "protobuf.wkt.google.protobuf.field_mask_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_فيلد_ماسك_ب_فيلد_ماسك": "protobuf.wkt.google.protobuf.field_mask_pb.FieldMask",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ك_شارب_فيتوريس_ب_C_شارب_فيتوريس": "protobuf.wkt.google.protobuf.c_sharp_features_pb.CSharpFeatures",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ك_شارب_فيتوريس_ب_ديسك": "protobuf.wkt.google.protobuf.c_sharp_features_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كب_خيارات_ب_ديسك": "protobuf.wkt.google.protobuf.cpp_options_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كب_فيتوريس_ب_ديسك": "protobuf.wkt.google.protobuf.cpp_features_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كب_فيتوريس_ب_كب_فيتوريس": "protobuf.wkt.google.protobuf.cpp_features_pb.CppFeatures",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كب_ملف_خيارات_ب_ديسك": "protobuf.wkt.google.protobuf.cpp_file_options_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كب_ملف_خيارات_ب_كب_ملف_خيارات": "protobuf.wkt.google.protobuf.cpp_file_options_pb.CppFileOptions",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كومبيلير_بلوجين_ب_ديسك": "protobuf.wkt.google.protobuf.compiler.plugin_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كومبيلير_بلوجين_ب_فيرسيون": "protobuf.wkt.google.protobuf.compiler.plugin_pb.Version",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كومبيلير_بلوجين_ب_كود_جينيراتور_ريسبونس": "protobuf.wkt.google.protobuf.compiler.plugin_pb.CodeGeneratorResponse",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كومبيلير_بلوجين_ب_كود_جينيراتور_ريكويست": "protobuf.wkt.google.protobuf.compiler.plugin_pb.CodeGeneratorRequest",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_خيار": "protobuf.wkt.google.protobuf.type_pb.Option",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_ديسك": "protobuf.wkt.google.protobuf.type_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_سينتاكس": "protobuf.wkt.google.protobuf.type_pb.Syntax",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_فيلد": "protobuf.wkt.google.protobuf.type_pb.Field",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_نوع": "protobuf.wkt.google.protobuf.type_pb.Type",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_ينوم": "protobuf.wkt.google.protobuf.type_pb.Enum",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_ينوم_قيمة": "protobuf.wkt.google.protobuf.type_pb.EnumValue",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_U_صحيح_32_قيمة": "protobuf.wkt.google.protobuf.wrappers_pb.UInt32Value",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_U_صحيح_64_قيمة": "protobuf.wkt.google.protobuf.wrappers_pb.UInt64Value",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_بايتات_قيمة": "protobuf.wkt.google.protobuf.wrappers_pb.BytesValue",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_داوبل_قيمة": "protobuf.wkt.google.protobuf.wrappers_pb.DoubleValue",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_ديسك": "protobuf.wkt.google.protobuf.wrappers_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_صحيح_32_قيمة": "protobuf.wkt.google.protobuf.wrappers_pb.Int32Value",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_صحيح_64_قيمة": "protobuf.wkt.google.protobuf.wrappers_pb.Int64Value",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_عشري_قيمة": "protobuf.wkt.google.protobuf.wrappers_pb.FloatValue",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_منطقي_قيمة": "protobuf.wkt.google.protobuf.wrappers_pb.BoolValue",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_نص_قيمة": "protobuf.wkt.google.protobuf.wrappers_pb.StringValue",
    "بروتوبوف_وكت_جوجل_بروتوبوف_يمبتي_ب_ديسك": "protobuf.wkt.google.protobuf.empty_pb.desc",
    "بروتوبوف_وكت_جوجل_بروتوبوف_يمبتي_ب_يمبتي": "protobuf.wkt.google.protobuf.empty_pb.Empty",
}

PROTOBUF_PY_PURE_CONSTS = {
    "بروتوبوف_تكستب_TYPE_تشيكينج": "protobuf.txtpb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_أي_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.any_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ابي_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.api_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_تيميستامب_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.timestamp_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جافا_فيتوريس_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.java_features_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جسون_خيارات_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.json_options_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جسون_ينومفالوي_خيارات_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.json_enumvalue_options_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_جو_فيتوريس_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.go_features_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_دوراتيون_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.duration_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.descriptor_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_سيمبول_فيسيبيليتي_فيسيبيليتي_LOCAL": "protobuf.wkt.google.protobuf.descriptor_pb.SymbolVisibility.VISIBILITY_LOCAL",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_سيمبول_فيسيبيليتي_فيسيبيليتي_UNSET": "protobuf.wkt.google.protobuf.descriptor_pb.SymbolVisibility.VISIBILITY_UNSET",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_سيمبول_فيسيبيليتي_فيسيبيليتي_يكسبورت": "protobuf.wkt.google.protobuf.descriptor_pb.SymbolVisibility.VISIBILITY_EXPORT",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_MAX": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.MAX",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_بروتو2": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.PROTO2",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_بروتو3": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.PROTO3",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_ليجاسي": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.LEGACY",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_ونستابل": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.UNSTABLE",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_ونكنون": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.UNKNOWN",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_يديتيون_1_TEST_ONLY": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.EDITION_1_TEST_ONLY",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_يديتيون_2023": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.EDITION_2023",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_يديتيون_2024": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.EDITION_2024",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_يديتيون_2026": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.EDITION_2026",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_يديتيون_2_TEST_ONLY": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.EDITION_2_TEST_ONLY",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_يديتيون_99997_TEST_ONLY": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.EDITION_99997_TEST_ONLY",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_يديتيون_99998_TEST_ONLY": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.EDITION_99998_TEST_ONLY",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ديسكريبتور_ب_يديتيون_يديتيون_99999_TEST_ONLY": "protobuf.wkt.google.protobuf.descriptor_pb.Edition.EDITION_99999_TEST_ONLY",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ساورك_كونتيكست_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.source_context_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ستروكت_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.struct_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ستروكت_ب_نول_قيمة_NULL_VALUE": "protobuf.wkt.google.protobuf.struct_pb.NullValue.NULL_VALUE",
    "بروتوبوف_وكت_جوجل_بروتوبوف_فيلد_ماسك_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.field_mask_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ك_شارب_فيتوريس_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.c_sharp_features_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كب_خيارات_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.cpp_options_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كب_فيتوريس_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.cpp_features_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كب_ملف_خيارات_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.cpp_file_options_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_كومبيلير_بلوجين_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.compiler.plugin_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.type_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_سينتاكس_بروتو2": "protobuf.wkt.google.protobuf.type_pb.Syntax.PROTO2",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_سينتاكس_بروتو3": "protobuf.wkt.google.protobuf.type_pb.Syntax.PROTO3",
    "بروتوبوف_وكت_جوجل_بروتوبوف_نوع_ب_سينتاكس_يديتيونس": "protobuf.wkt.google.protobuf.type_pb.Syntax.EDITIONS",
    "بروتوبوف_وكت_جوجل_بروتوبوف_ورابيرس_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.wrappers_pb.TYPE_CHECKING",
    "بروتوبوف_وكت_جوجل_بروتوبوف_يمبتي_ب_TYPE_تشيكينج": "protobuf.wkt.google.protobuf.empty_pb.TYPE_CHECKING",
}

IMPORT_MODULES = ['protobuf', 'protobuf.txtpb', 'protobuf.wkt.google.protobuf.any_pb', 'protobuf.wkt.google.protobuf.api_pb', 'protobuf.wkt.google.protobuf.c_sharp_features_pb', 'protobuf.wkt.google.protobuf.compiler.plugin_pb', 'protobuf.wkt.google.protobuf.cpp_features_pb', 'protobuf.wkt.google.protobuf.cpp_file_options_pb', 'protobuf.wkt.google.protobuf.cpp_options_pb', 'protobuf.wkt.google.protobuf.descriptor_pb', 'protobuf.wkt.google.protobuf.duration_pb', 'protobuf.wkt.google.protobuf.empty_pb', 'protobuf.wkt.google.protobuf.field_mask_pb', 'protobuf.wkt.google.protobuf.go_features_pb', 'protobuf.wkt.google.protobuf.java_features_pb', 'protobuf.wkt.google.protobuf.json_enumvalue_options_pb', 'protobuf.wkt.google.protobuf.json_options_pb', 'protobuf.wkt.google.protobuf.source_context_pb', 'protobuf.wkt.google.protobuf.struct_pb', 'protobuf.wkt.google.protobuf.timestamp_pb', 'protobuf.wkt.google.protobuf.type_pb', 'protobuf.wkt.google.protobuf.wrappers_pb']
IMPORT_CHECK = r"(?<![\w.])(?:protobuf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROTOBUF_PY_PURE_HELP = [
    "# protobuf_py_pure - مكتبة protobuf للغة APL",
]

_PROTOBUF_PY_PURE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _protobuf_py_pure_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROTOBUF_PY_PURE_CONSTS:
        return PROTOBUF_PY_PURE_CONSTS[word]
    if word in PROTOBUF_PY_PURE_FUNCS:
        return PROTOBUF_PY_PURE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROTOBUF_PY_PURE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROTOBUF_PY_PURE_TOKEN.sub(_protobuf_py_pure_replace, text)
