#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""在 Linux(WSL) 上用官方 Electron darwin 包交叉组装 macOS App：
 - 保留框架符号链接；重命名 App/Helper/可执行文件并改 Info.plist
 - 内置 Resources/app（main.js + package.json + site）
 - rcodesign ad-hoc 签名（bundle 递归）
 - 输出保留符号链接与权限的 zip（macOS Archive Utility / ditto 可解）
用法: python3 build_mac.py <fallback_dir> <repo_dir> <rcodesign_bin> <out_dir>
"""
import os, sys, stat, shutil, plistlib, subprocess, zipfile, time

FB, REPO, RC, OUT = sys.argv[1:5]
APP_ID = 'com.yuansec.stemviz'
VER = '1.4.0'
BUILD = '140'

HELPERS = {
    'Electron Helper.app': ('StemVizKit Helper.app', 'StemVizKit Helper', '.helper'),
    'Electron Helper (GPU).app': ('StemVizKit Helper (GPU).app', 'StemVizKit Helper (GPU)', '.helper.gpu'),
    'Electron Helper (Renderer).app': ('StemVizKit Helper (Renderer).app', 'StemVizKit Helper (Renderer)', '.helper.renderer'),
    'Electron Helper (Plugin).app': ('StemVizKit Helper (Plugin).app', 'StemVizKit Helper (Plugin)', '.helper.plugin'),
}


def extract_with_links(zpath, dest):
    if os.path.exists(dest):
        shutil.rmtree(dest)
    os.makedirs(dest)
    z = zipfile.ZipFile(zpath)
    for info in z.infolist():
        name = info.filename
        target = os.path.join(dest, name)
        mode = info.external_attr >> 16
        if name.endswith('/'):
            os.makedirs(target, exist_ok=True)
            continue
        os.makedirs(os.path.dirname(target), exist_ok=True)
        if stat.S_ISLNK(mode):
            os.symlink(z.read(info).decode('utf-8'), target)
        else:
            with open(target, 'wb') as f:
                f.write(z.read(info))
            perm = stat.S_IMODE(mode) or 0o644
            os.chmod(target, perm)
    z.close()


def write_plist(path, p):
    with open(path, 'wb') as f:
        plistlib.dump(p, f, fmt=plistlib.FMT_XML, sort_keys=False)


def build_one(arch):
    t0 = time.time()
    work = os.path.join(FB, 'work-' + arch)
    if os.path.exists(work):
        shutil.rmtree(work)
    os.makedirs(work)
    extract_with_links(os.path.join(FB, 'electron-darwin-%s.zip' % arch), work)
    src_app = os.path.join(work, 'Electron.app')
    app = os.path.join(work, 'StemVizKit.app')
    os.rename(src_app, app)

    # 1) main executable
    mac = os.path.join(app, 'Contents/MacOS')
    os.rename(os.path.join(mac, 'Electron'), os.path.join(mac, 'StemVizKit'))

    # 2) helpers
    fw = os.path.join(app, 'Contents/Frameworks')
    for old_dir, (new_dir, new_exe, id_suffix) in HELPERS.items():
        old_p = os.path.join(fw, old_dir)
        if not os.path.isdir(old_p):
            print('  (skip missing helper)', old_dir)
            continue
        new_p = os.path.join(fw, new_dir)
        os.rename(old_p, new_p)
        old_exe = old_dir[:-4]  # strip .app
        exe_dir = os.path.join(new_p, 'Contents/MacOS')
        if os.path.exists(os.path.join(exe_dir, old_exe)):
            os.rename(os.path.join(exe_dir, old_exe), os.path.join(exe_dir, new_exe))
        pl = os.path.join(new_p, 'Contents/Info.plist')
        p = plistlib.loads(open(pl, 'rb').read())
        p['CFBundleIdentifier'] = APP_ID + id_suffix
        p['CFBundleName'] = new_exe
        p['CFBundleExecutable'] = new_exe
        if 'CFBundleDisplayName' in p:
            p['CFBundleDisplayName'] = new_exe
        write_plist(pl, p)

    # 3) main Info.plist
    pl = os.path.join(app, 'Contents/Info.plist')
    p = plistlib.loads(open(pl, 'rb').read())
    p['CFBundleExecutable'] = 'StemVizKit'
    p['CFBundleIdentifier'] = APP_ID
    p['CFBundleName'] = 'StemVizKit'
    p['CFBundleDisplayName'] = 'StemVizKit'
    p['CFBundleShortVersionString'] = VER
    p['CFBundleVersion'] = BUILD
    p['CFBundleIconFile'] = 'icon.icns'
    p['NSHumanReadableCopyright'] = 'MIT License'
    p.pop('ElectronAsarIntegrity', None)
    write_plist(pl, p)

    # 4) Resources
    res = os.path.join(app, 'Contents/Resources')
    for f in ('default_app.asar', 'electron.icns'):
        fp = os.path.join(res, f)
        if os.path.exists(fp):
            os.remove(fp)
    shutil.copy2(os.path.join(REPO, 'desktop/icon.icns'), os.path.join(res, 'icon.icns'))
    appdir = os.path.join(res, 'app')
    os.makedirs(os.path.join(appdir, 'site'))
    shutil.copy2(os.path.join(REPO, 'desktop/main.js'), os.path.join(appdir, 'main.js'))
    shutil.copy2(os.path.join(REPO, 'desktop/package.json'), os.path.join(appdir, 'package.json'))
    os.chmod(os.path.join(appdir, 'main.js'), 0o644)
    os.chmod(os.path.join(appdir, 'package.json'), 0o644)
    site = os.path.join(appdir, 'site')
    shutil.copy2(os.path.join(REPO, '总目录.html'), os.path.join(site, '总目录.html'))
    for d in ('数学', '物理', '化学'):
        shutil.copytree(os.path.join(REPO, d), os.path.join(site, d))
    n_html = sum(1 for _, _, fs in os.walk(site) for f in fs if f.endswith('.html'))
    print('[%s] site html = %d' % (arch, n_html))

    # 5) ad-hoc sign with rcodesign (recursive bundle)
    print('[%s] rcodesign sign ...' % arch)
    r = subprocess.run([RC, 'sign', app], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = r.stdout.decode('utf-8', 'replace')
    print('\n'.join(out.splitlines()[-14:]))
    if r.returncode != 0:
        raise SystemExit('rcodesign sign failed for %s (exit %d)' % (arch, r.returncode))
    if 'could not find main executable' in out:
        raise SystemExit('rcodesign could not sign nested helper for ' + arch)

    # 6) zip preserving symlinks & permissions
    zpath = os.path.join(OUT, 'StemVizKit-1.4.0-mac-%s.zip' % arch)
    if os.path.exists(zpath):
        os.remove(zpath)
    top = work
    n_files = n_links = 0
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for root, dirs, files in os.walk(app, followlinks=False):
            # dirs may include symlinks to dirs; os.walk lists them in dirs
            relroot = os.path.relpath(root, top).replace(os.sep, '/')
            zi = zipfile.ZipInfo(relroot + '/')
            zi.create_system = 3
            zi.external_attr = ((stat.S_IFDIR | 0o755) << 16) | 0x10
            z.writestr(zi, b'')
            for name in list(dirs):
                full = os.path.join(root, name)
                if os.path.islink(full):
                    dirs.remove(name)  # don't descend
                    zi = zipfile.ZipInfo(os.path.relpath(full, top).replace(os.sep, '/'))
                    zi.create_system = 3
                    zi.external_attr = (stat.S_IFLNK | 0o777) << 16
                    z.writestr(zi, os.readlink(full))
                    n_links += 1
            for name in files:
                full = os.path.join(root, name)
                arc = os.path.relpath(full, top).replace(os.sep, '/')
                if os.path.islink(full):
                    zi = zipfile.ZipInfo(arc)
                    zi.create_system = 3
                    zi.external_attr = (stat.S_IFLNK | 0o777) << 16
                    z.writestr(zi, os.readlink(full))
                    n_links += 1
                else:
                    st = os.stat(full)
                    zi = zipfile.ZipInfo.from_file(full, arc)
                    zi.create_system = 3
                    zi.external_attr = (stat.S_IFREG | stat.S_IMODE(st.st_mode)) << 16
                    zi.compress_type = zipfile.ZIP_DEFLATED
                    with open(full, 'rb') as f:
                        z.writestr(zi, f.read())
                    n_files += 1
    print('[%s] zip=%s files=%d symlinks=%d size=%.1f MB (%.0fs)' % (
        arch, zpath, n_files, n_links, os.path.getsize(zpath) / 1048576.0, time.time() - t0))


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for arch in ('arm64', 'x64'):
        build_one(arch)
    print('MAC_BUILD_DONE')