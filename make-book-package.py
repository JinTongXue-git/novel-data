#!/usr/bin/env python3
"""把 books/<书>/ 目录组装成小说素材空间可导入的整书包 zip。
用法: python3 make-book-package.py books/jindan-yifu [输出.zip]
zip 结构与空间页面导出一致: manifest.json 在根, images/ 按分类分层放照片本体
(.b64 解码后入包), 快照图放 images/map/快照/。"""
import base64, json, os, sys, zipfile
book_dir = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.basename(book_dir.rstrip('/')) + '-package.zip'
manifest = json.load(open(os.path.join(book_dir, 'manifest.json')))
n = 0
with zipfile.ZipFile(out, 'w', zipfile.ZIP_STORED) as z:
    z.writestr('manifest.json', json.dumps(manifest, ensure_ascii=False))
    for img in manifest['images']:
        b64 = os.path.join(book_dir, img['path'] + '.b64')
        data = base64.b64decode(open(b64).read())
        assert len(data) == img['bytes'], (img['path'], len(data), img['bytes'])
        z.writestr(img['path'], data); n += 1
    snap_dir = os.path.join(book_dir, 'images/map/快照')
    if os.path.isdir(snap_dir):
        for f in sorted(os.listdir(snap_dir)):
            if f.endswith('.b64'):
                z.writestr('images/map/快照/' + f[:-4],
                           base64.b64decode(open(os.path.join(snap_dir, f)).read())); n += 1
print(f'{out}: manifest + {n} 张照片本体, {os.path.getsize(out)} bytes')
