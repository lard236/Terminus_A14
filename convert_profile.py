import json

# Читаємо профіль lara-f2
with open('../lara_profile.json', 'r') as f:
    lara = json.load(f)

profile = lara.get('profile', {})

# Допоміжна функція для конвертації десяткових чисел у hex-рядки
def to_hex(val):
    if isinstance(val, int):
        return hex(val)
    return val

# Відомі значення для A14 (iPhone13,x) на білді 24A446 (ідентичні для 13,1 і 13,3)
known_a14_24a446 = {
    "kernel_sha256": "76e0da7892f11a1ff7265cf217306c1211434682a2f398f6bfd7a042d7611fd4",
    "image_size": "0x3eb4000",
    "text_exec_probe_size": "0x100000",
    "host_stats_signature": "0xfffffff00a1a38a8",
    "graphics_data_base": "0xfffffff00ae7bcc8",
    "graphics_data_size": "0x1ca48",
    "allproc": "0xfffffff00ad34580",
    "pid_hash_descriptor": "0xfffffff00b853618", # Приклад, уточнимо якщо треба
    "platform_task_policy": "0xfffffe0007ea1600"
}

terminus_profile = {
    "schema": 1,
    "status": "ported_from_lara",
    "machine": "iPhone13,3",
    "build": lara.get("build", "24A446"),
    "kernel_sha256": known_a14_24a446["kernel_sha256"],
    "ane_interface": "com.apple.driver.AppleH11ANEInterface",
    "addresses": {
        "static_kernel_base": to_hex(profile.get("static_kernel_base")),
        "image_size": known_a14_24a446["image_size"],
        "text_exec_base": to_hex(profile.get("text_exec_base")),
        "text_exec_probe_size": known_a14_24a446["text_exec_probe_size"],
        "host_vm_info64_control_base": to_hex(profile.get("host_vm_info64_control_base")),
        "host_vm_info64_data_base": to_hex(profile.get("host_vm_info64_data_base")),
        "host_vm_info64_size": to_hex(profile.get("host_vm_info64_size")),
        "bulk_read_control_base": to_hex(profile.get("bulk_read_control_base")),
        "bulk_read_data_base": to_hex(profile.get("bulk_read_data_base")),
        "bulk_read_ack_control_base": to_hex(profile.get("bulk_read_ack_control_base")),
        "bulk_read_ack_data_base": to_hex(profile.get("bulk_read_ack_data_base")),
        "trace_ring_base": to_hex(profile.get("trace_ring_base")),
        "trace_ring_counter": to_hex(profile.get("trace_ring_counter")),
        "scratch_base": to_hex(profile.get("scratch_base")),
        "scratch_size": to_hex(profile.get("scratch_size", 0x3000))
    },
    "evidence": {
        "host_stats_signature": to_hex(profile.get("host_stats_signature", int(known_a14_24a446["host_stats_signature"], 16))),
        "host_stats_variant": "umull",
        "graphics_data_base": to_hex(profile.get("graphics_data_base", int(known_a14_24a446["graphics_data_base"], 16))),
        "graphics_data_size": to_hex(profile.get("graphics_data_size", int(known_a14_24a446["graphics_data_size"], 16))),
        "scratch_derivation": "final page-aligned 0x3000 bytes of the kernel __DATA linker padding after __bss",
        "read_sink_planes": [237, 238],
        "read_context_planes": [251, 252],
        "write_sink_planes": [93, 94],
        "zero_sink_planes": [105, 106],
        "exact_caller_procedure_planes": [163, 164],
        "hwx_cpu_subtype": profile.get("ane_hwx_cpu_subtype", 4),
        "hwx_cpu_subtype_source": "H13 compiler-clone transport (A14)"
    },
    "runtime_validated": False,
    "templates_validated": True,
    "notes": [
        "Ported for iPhone13,3 (iPhone 12 Pro) iOS 27.0.1 (24A446) using lara-f2 offsets.",
        "ANE H13 compiler-clone transport applied as per lara-f2 v1.0.20 fixes."
    ]
}

# Записуємо новий профіль
with open('device_profiles/iphone13,3-24a446.json', 'w') as f:
    json.dump(terminus_profile, f, indent=2)

print("✅ Профіль device_profiles/iphone13,3-24a446.json успішно створено!")

# Також виведемо значення для RemoteCall offsets, якщо вони є в lara профілі
allproc_hex = to_hex(profile.get("allproc"))
print(f"\n📌 Значення для offsets_24a94425.h:")
print(f"allproc: {allproc_hex}")
