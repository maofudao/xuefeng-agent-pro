#!/usr/bin/env python3
"""构建雪峰Agent Pro 桌面应用"""
import os
import sys
import shutil
import subprocess

def build():
    src = os.path.dirname(os.path.abspath(__file__))
    dist = os.path.join(src, 'dist')
    build_dir = os.path.join(src, 'build')

    for d in [dist, build_dir]:
        if os.path.exists(d):
            shutil.rmtree(d)

    print("正在构建雪峰Agent Pro 桌面应用...")
    print(f"源目录: {src}")
    print()

    cmd = [
        sys.executable, '-m', 'PyInstaller',
        '--name=雪峰AgentPro',
        '--onefile',
        '--windowed',
        '--noconfirm',
        '--clean',
        f'--add-data={os.path.join(src, "admission_clean.db.gz")};.',
        f'--add-data={os.path.join(src, "img_suit.png")};.',
        f'--add-data={os.path.join(src, "img_scifi.png")};.',
        f'--add-data={os.path.join(src, "index.html")};.',
        '--hidden-import=webview',
        '--hidden-import=webview.platforms',
    ]

    icon = os.path.join(src, 'favicon.ico')
    if os.path.exists(icon):
        cmd.append(f'--icon={icon}')

    manifest = os.path.join(src, 'app.manifest')
    if os.path.exists(manifest):
        cmd.append(f'--manifest={manifest}')

    cmd.append(os.path.join(src, 'app.py'))

    print(' '.join(cmd))
    print()

    subprocess.run(cmd, check=True, cwd=src)

    exe_path = os.path.join(dist, '雪峰AgentPro.exe')
    if os.path.exists(exe_path):
        size_mb = os.path.getsize(exe_path) / (1024 * 1024)
        print(f"\n构建成功!")
        print(f"输出: {exe_path}")
        print(f"大小: {size_mb:.1f} MB")
    else:
        exe_path = os.path.join(dist, '雪峰AgentPro')
        if os.path.exists(exe_path):
            size_mb = os.path.getsize(exe_path) / (1024 * 1024)
            print(f"\n构建成功!")
            print(f"输出: {exe_path}")
            print(f"大小: {size_mb:.1f} MB")
        else:
            print("构建失败: 未找到输出文件")
            sys.exit(1)

if __name__ == '__main__':
    build()
