#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2024 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.extract import extract_fns_user_type
from extract_utils.extract_star import (
    extract_star_firmware,
    star_firmware_regex,
)
from extract_utils.fixups_blob import (
    BlobFixupCtx,
    File,
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import lib_fixups
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)
from extract_utils.tools import (
    llvm_objdump_path,
)
from extract_utils.utils import (
    run_cmd,
)

namespace_imports = [
    'vendor/motorola/sm7435-common',
    'hardware/motorola',
    'hardware/qcom-caf/sm8450-6.6',
    'vendor/qcom/opensource/commonsys-intf/display',
]


def blob_fixup_graphic_buffer_size(
    ctx: BlobFixupCtx,
    file: File,
    file_path: str,
    *args,
    **kwargs,
):
    for line in run_cmd(
        [
            llvm_objdump_path,
            '--disassemble-all',
            file_path,
        ]
    ).splitlines():
        line = line.split(maxsplit=5)
        if len(line) != 6:
            continue

        # The size of GraphicBuffer changed from 0x100 to 0xd30
        offset, _, instruction, register, value, _ = line
        if instruction == 'mov' and register[:-1] == 'w0' and value == '#0x100':
            with open(file_path, 'rb+') as f:
                f.seek(int(offset[:-1], 16))
                f.write(b'\x00\xa6\x81\x52')  # AArch64 mov w0, #0xd30


blob_fixups: blob_fixups_user_type = {
    (
        'vendor/lib64/camera/components/com.vidhance.node.ica.so',
        'vendor/lib64/camera/components/com.vidhance.node.processing.so',
    ): blob_fixup().call(
        blob_fixup_graphic_buffer_size,
        [
            '_ZN7android13GraphicBufferC1EjjijmNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE',
            '_ZN7android13GraphicBufferC1EPK13native_handleNS0_16HandleWrapMethodEjjijmj',
        ],
    ),
    (
        'vendor/lib64/camera/com.mot.eeprom.mot_gt24p128f_imx896_eeprom.so',
        'vendor/lib64/camera/com.mot.eeprom.mot_gt24p128f_ov50a_eeprom.so',
        'vendor/lib64/camera/com.mot.eeprom.mot_gt24p64e_gc13a2_eeprom.so',
        'vendor/lib64/camera/com.mot.eeprom.mot_gt24p64e_hi1336_eeprom.so',
        'vendor/lib64/camera/com.mot.eeprom.mot_gt24p64e_s5kjd1_eeprom.so',
        'vendor/lib64/camera/com.qti.ois.mot_dw9784.so',
        'vendor/lib64/camera/com.qti.sensor.mot_gc13a2.so',
        'vendor/lib64/camera/com.qti.sensor.mot_hi1336.so',
        'vendor/lib64/camera/com.qti.sensor.mot_imx896.so',
        'vendor/lib64/camera/com.qti.sensor.mot_ov50a.so',
        'vendor/lib64/camera/com.qti.sensor.mot_s5kjd1.so',
        'vendor/lib64/camera/components/com.qti.camx.chiiqutils.so',
        'vendor/lib64/camera/components/com.qti.node.depth.so',
        'vendor/lib64/camera/components/com.qti.node.dewarp.so',
        'vendor/lib64/camera/components/com.qti.node.eisv2.so',
        'vendor/lib64/camera/components/com.qti.node.eisv3.so',
        'vendor/lib64/camera/components/com.qti.node.gme.so',
        'vendor/lib64/camera/components/com.qti.node.gyrornn.so',
        'vendor/lib64/camera/components/com.qti.node.hdr10pgen.so',
        'vendor/lib64/camera/components/com.qti.node.hdr10phist.so',
        'vendor/lib64/camera/components/com.qti.node.ml.so',
        'vendor/lib64/camera/components/com.qti.node.mlinference.so',
        'vendor/lib64/camera/components/com.qti.node.swec.so',
        'vendor/lib64/camera/components/com.qti.node.swregistration.so',
        'vendor/lib64/camera/components/com.qti.stats.cnndriver.so',
        'vendor/lib64/camera/components/libdepthmapwrapper_secure.so',
        'vendor/lib64/com.qti.chiusecaseselector.so',
        'vendor/lib64/com.qti.feature2.anchorsync.so',
        'vendor/lib64/com.qti.feature2.demux.so',
        'vendor/lib64/com.qti.feature2.derivedoffline.so',
        'vendor/lib64/com.qti.feature2.frameselect.so',
        'vendor/lib64/com.qti.feature2.fusion.so',
        'vendor/lib64/com.qti.feature2.generic.so',
        'vendor/lib64/com.qti.feature2.gs.netrani.so',
        'vendor/lib64/com.qti.feature2.hdr.so',
        'vendor/lib64/com.qti.feature2.mcreprocrt.so',
        'vendor/lib64/com.qti.feature2.memcpy.so',
        'vendor/lib64/com.qti.feature2.mfsr.netrani.so',
        'vendor/lib64/com.qti.feature2.mfsr.sm8450.so',
        'vendor/lib64/com.qti.feature2.mfsr.so',
        'vendor/lib64/com.qti.feature2.ml.fillmore.so',
        'vendor/lib64/com.qti.feature2.ml.so',
        'vendor/lib64/com.qti.feature2.mux.so',
        'vendor/lib64/com.qti.feature2.qcfa.so',
        'vendor/lib64/com.qti.feature2.rawhdr.so',
        'vendor/lib64/com.qti.feature2.realtimeserializer.so',
        'vendor/lib64/com.qti.feature2.rt.so',
        'vendor/lib64/com.qti.feature2.rtmcx.so',
        'vendor/lib64/com.qti.feature2.serializer.so',
        'vendor/lib64/com.qti.feature2.statsregeneration.so',
        'vendor/lib64/com.qti.feature2.stub.so',
        'vendor/lib64/com.qti.feature2.swmf.so',
        'vendor/lib64/com.qualcomm.mcx.distortionmapper.so',
        'vendor/lib64/com.qualcomm.mcx.linearmapper.so',
        'vendor/lib64/com.qualcomm.mcx.policy.mfl.so',
        'vendor/lib64/com.qualcomm.mcx.policy.xr.so',
        'vendor/lib64/com.qualcomm.qti.mcx.usecase.extension.so',
        'vendor/lib64/hw/camera.qcom.so',
        'vendor/lib64/libarcsoft_chi_utils.so',
        'vendor/lib64/libcamera_nn_stub.so',
        'vendor/lib64/libcamerapostproc.so',
        'vendor/lib64/libcamxhwnodecontext.so',
        'vendor/lib64/libcamxifestriping.so',
        'vendor/lib64/libhme.so',
        'vendor/lib64/libipebpsstriping.so',
        'vendor/lib64/libipebpsstriping170.so',
        'vendor/lib64/libipebpsstriping480.so',
        'vendor/lib64/libjpege.so',
        'vendor/lib64/libmctfengine_stub.so',
        'vendor/lib64/libmfec.so',
        'vendor/lib64/libmmcamera_bestats.so',
        'vendor/lib64/libmmcamera_cac.so',
        'vendor/lib64/libmmcamera_lscv35.so',
        'vendor/lib64/libmmcamera_lut2d.so',
        'vendor/lib64/libmmcamera_mfnr.so',
        'vendor/lib64/libmmcamera_mfnr_t4.so',
        'vendor/lib64/libmmcamera_pdpc.so',
        'vendor/lib64/libopestriping.so',
        'vendor/lib64/libtfestriping.so',
        'vendor/lib64/libubifocus.so',
    ): blob_fixup()
        .remove_needed('android.hardware.graphics.allocator@4.0.so')
        .remove_needed('android.hardware.graphics.common@1.1.so')
        .remove_needed('android.hardware.graphics.mapper@4.0.so')
        .remove_needed('libgralloc.qti.so')
        .remove_needed('libgralloctypes.so')
        .remove_needed('vendor.qti.hardware.display.allocator@4.0.so')
        .remove_needed('vendor.qti.hardware.display.mapper@4.0.so')
        .remove_needed('vendor.qti.hardware.display.mapperextensions@1.1.so'),
    (
        'vendor/lib64/camera/components/com.qti.node.sw2dlut.so',
        'vendor/lib64/camera/components/com.qti.node.swaidenoiser.so',
        'vendor/lib64/camera/components/com.qti.node.swbestats.so',
        'vendor/lib64/camera/components/com.qti.node.swfusion.so',
        'vendor/lib64/camera/components/com.qti.node.swhme.so',
        'vendor/lib64/camera/components/com.qti.node.swlsc.so',
        'vendor/lib64/camera/components/com.qti.node.swmctf.so',
        'vendor/lib64/camera/components/com.qti.node.swmfnr.so',
        'vendor/lib64/camera/components/com.qti.node.swpdpc.so',
        'vendor/lib64/camera/components/com.qti.node.swvrt.so',
        'vendor/lib64/libcamxswispiqmodule.so',
        'vendor/lib64/libcom.qti.chinodeutils.so',
        'vendor/lib64/libqllengine.so',
    ): blob_fixup()
        .remove_needed('android.hardware.graphics.common@1.1.so'),
    (
        'vendor/bin/hw/vendor.qti.camera.provider-service_64',
        'vendor/lib64/camx.device-impl.so',
        'vendor/lib64/camx.provider-impl.so',
    ): blob_fixup()
        .remove_needed('libgralloctypes.so'),
    'vendor/lib64/hw/com.qti.chi.override.so': blob_fixup()
        .remove_needed('android.hardware.graphics.allocator@4.0.so')
        .remove_needed('android.hardware.graphics.common@1.1.so')
        .remove_needed('libgralloc.qti.so')
        .remove_needed('libgralloctypes.so')
        .remove_needed('vendor.qti.hardware.display.mapperextensions@1.1.so'),
    ('vendor/lib64/libcamximageformatutils.so','vendor/lib64/vendor.qti.hardware.camera.postproc@1.0-service-impl.so'): blob_fixup()
        .remove_needed('android.hardware.graphics.allocator-V1-ndk.so')
        .remove_needed('android.hardware.graphics.common@1.1.so')
        .remove_needed('android.hardware.graphics.common@1.2.so')
        .remove_needed('android.hardware.graphics.mapper@2.1.so')
        .remove_needed('libdisplayconfig.qti.so')
        .remove_needed('libgralloc.qti.so')
        .remove_needed('libgralloccore.so')
        .remove_needed('libgralloctypes.so')
        .remove_needed('libgrallocutils.so'),
    'vendor/lib64/vendor.qti.hardware.camera.postproc@1.0-service-impl.so': blob_fixup()
        .remove_needed('android.hardware.graphics.allocator@4.0.so')
        .remove_needed('android.hardware.graphics.mapper@4.0.so')
        .remove_needed('libmapperutils.so'),
}

extract_fns: extract_fns_user_type = {
    star_firmware_regex: extract_star_firmware,
}

module = ExtractUtilsModule(
    'avatrn',
    'motorola',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
    add_generated_carriersettings=True,
    add_firmware_proprietary_file=True,
    extract_fns=extract_fns,
)

if __name__ == '__main__':
    utils = ExtractUtils.device_with_common(module, 'sm7435-common', module.vendor)
    utils.run()
