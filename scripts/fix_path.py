import winreg
import ctypes
import sys

HWND_BROADCAST = 0xFFFF
WM_SETTINGCHANGE = 0x001A
SMTO_ABORTIFHUNG = 0x0002

def broadcast_change():
    ctypes.windll.user32.SendMessageTimeoutW(HWND_BROADCAST, WM_SETTINGCHANGE, 0, "Environment", SMTO_ABORTIFHUNG, 5000, 0)

key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Environment', 0, winreg.KEY_READ | winreg.KEY_WRITE)
current_path = winreg.QueryValueEx(key, 'Path')[0]
entries = current_path.split(';')

corrupted_keywords = [
    "Program Files\\Git\\windows\\system32", "Program Files\\Git\\windows\\System32",
    "Program Files\\Git\\windows\\", "Program Files\\Git\\WINDOWS\\system32",
    "Program Files\\Git\\WINDOWS\\System32", "Program Files\\Git\\WINDOWS\\",
    "Program Files\\Git\\Users\\", "Program Files\\Git\\Program Files\\",
    "Program Files\\Git\\MinGW\\bin", "Program Files\\Git\\MATLAB\\",
    "Program Files\\Git\\BtSoft\\", "Program Files\\Git\\altera\\",
    "Program Files\\Git\\Windows Kits\\", "Program Files\\Git\\NODEJS",
]

clean_entries = []
removed_count = 0

for e in entries:
    e_stripped = e.strip()
    if not e_stripped:
        continue
    if len(e_stripped) == 1 and e_stripped.isalpha():
        removed_count += 1
        continue
    is_corrupted = False
    for kw in corrupted_keywords:
        if kw.lower() in e_stripped.lower():
            is_corrupted = True
            removed_count += 1
            break
    if not is_corrupted:
        clean_entries.append(e_stripped)

seen = set()
unique_entries = []
for e in clean_entries:
    if e.lower() not in seen:
        seen.add(e.lower())
        unique_entries.append(e)

new_path = ';'.join(unique_entries)
winreg.SetValueEx(key, 'Path', 0, winreg.REG_SZ, new_path)
winreg.CloseKey(key)
broadcast_change()
print(f"修复完成！PATH: {len(entries)} -> {len(unique_entries)} 个条目")
