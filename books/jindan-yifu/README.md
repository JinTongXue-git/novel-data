# 《金丹遗府》数据包（2026-12-22 当前版）

原书当前数据：16章 / 55,299字 / 条目182（人物33、七图鉴、Markdown文档14）/
地图2张（主世界43地点、落霞秘境8地点、位置点16）/ 图片198张保留档本体
（7,714,834字节）+ 地图快照10张。

- manifest.json 是整书包 v2 清单，导入以它为准
- images/ 下 .b64 解码即照片本体，路径与 manifest 的 images[].path 对应
- 组装可导入 zip：回数据仓根目录跑 `python3 make-book-package.py books/jindan-yifu`
- 恢复与验证流程见元信息仓 wong-muse-handoff README
