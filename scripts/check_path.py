import winreg

key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Environment', 0, winreg.KEY_READ)
current_path = winreg.QueryValueEx(key, 'Path')[0]
entries = current_path.split(';')

print('=== 当前用户 PATH 分析 ===')
print(f'共 {len(entries)} 个条目\n')

corrupted_keywords = [
    "Program Files\\Git\\windows",
    "Program Files\\Git\\WINDOWS",
    "Program Files\\Git\\Users",
    "Program Files\\Git\\Program Files",
    "Program Files\\Git\\MinGW\\bin",
    "Program Files\\Git\\MATLAB",
    "Program Files\\Git\\BtSoft",
    "Program Files\\Git\\altera",
    "Program Files\\Git\\Windows Kits",
    "Program Files\\Git\\NODEJS",
]

for i, e in enumerate(entries, 1):
    e = e.strip()
    if not e:
        print(f'  {i:2d}. [空条目]')
        continue
    if len(e) == 1 and e.isalpha():
        print(f'  {i:2d}. [BAD-MSYS2碎片] "{e}"')
    elif any(kw.lower() in e.lower() for kw in corrupted_keywords):
        print(f'  {i:2d}. [BAD-MSYS2损坏] {e}')
    else:
        print(f'  {i:2d}. [OK] {e}')
