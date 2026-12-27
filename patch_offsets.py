import re

# Читаємо файл
with open('demo/app/remotecall/offsets_24a94425.h', 'r') as f:
    content = f.read()

# 1. Додаємо новий enum після KRWDuoRemoteCallTarget24A446H18
if 'KRWDuoRemoteCallTarget24A446H13_iPhone13_3' not in content:
    content = re.sub(
        r'(KRWDuoRemoteCallTarget24A446H18,)',
        r'\1\n    KRWDuoRemoteCallTarget24A446H13_iPhone13_3,',
        content
    )

# 2. Додаємо умову перевірки пристрою у KRWDuoRemoteCallCurrentTarget
if 'iPhone13,3' not in content:
    condition_block = '''    } else if (KRWDuoSystemValueEquals("hw.machine", "iPhone13,3") &&
               KRWDuoSystemValueEquals("kern.osversion", "24A446")) {
        target = KRWDuoRemoteCallTarget24A446H13_iPhone13_3;'''
    
    # Знаходимо останню умову перед else
    content = re.sub(
        r'(\} else \{\s+target=KRWDuoRemoteCallTargetUnsupported;)',
        condition_block + r'\n    \1',
        content
    )

# 3. Додаємо блок зі зміщеннями у KRWDuoRemoteCallOffsetsForCurrentTarget
if 'KRWDuoRemoteCallTarget24A446H13_iPhone13_3' in content and 'offsets.allproc = UINT64_C(0xfffffff00ad34580);' not in content:
    offsets_block = '''    if (target==KRWDuoRemoteCallTarget24A446H13_iPhone13_3) {
        static dispatch_once_t once;
        static KRWDuoRemoteCallOffsets offsets;
        dispatch_once(&once, ^{
            offsets.allproc = UINT64_C(0xfffffff00ad34580);
            offsets.pid_hash_descriptor = UINT64_C(0xfffffff00ad39618);
            offsets.platform_task_policy = UINT64_C(0xfffffff007ea1600);
            offsets.thread_control_port = 0x458;
        });
        return &offsets;
    }
'''
    
    # Знаходимо останній return NULL і вставляємо перед ним
    content = re.sub(
        r'(\s+return NULL;)',
        r'\n' + offsets_block + r'\1',
        content
    )

# Записуємо файл назад
with open('demo/app/remotecall/offsets_24a94425.h', 'w') as f:
    f.write(content)

print("✅ Файл offsets_24a94425.h успішно оновлено!")
