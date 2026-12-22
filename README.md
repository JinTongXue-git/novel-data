# novel-data（数据仓）

书架数据，2026-12-22 覆盖更新：原书《金丹遗府》当前完整数据
（16章 / 55,299字 / 条目182 / Markdown文档14 / 地图2张51地点 /
图片198张保留档本体）。旧版（0章、图片只有引用）已覆盖删除。

## 结构

```
shelf.json                     书架层：书清单、灵感池（空）、通用写作提示词30条
make-book-package.py           把 books/<书>/ 组装成可导入的整书包 zip
books/jindan-yifu/
  manifest.json                整书包清单 v2（bookUuid+指纹+书+全部条目+地图全表+图片登记）
  book.json                    书基本信息（manifest 的子集，方便速览）
  entities.json                全部条目182（人物33/七图鉴/章节16/Markdown文档14/关系等）
  maps.json                    地图全表（主世界43地点+落霞秘境8地点/位置点16/沙盒/备份）
  images-manifest.json         198张图片登记（分类/路径/字节/尺寸/引用关系）
  writing-prompts.json         本书条目内的写作提示词（当前为空，提示词在书架层，见 shelf.json 说明）
  images/                      198张照片本体（保留档）+10张地图快照，按分类分层
    cover/ characters/ atlas/{法宝,功法,植物,符箓,丹药,传承,宗门}/
    map/{主世界,落霞秘境}/底图/  materials/{地点图素材,人物素材}/  map/快照/
    每张以 <文件名>.b64 的 base64 文本存（GitHub 文本仓限制），解码即原图
```

## 照片本体说明（重要）

198张全是**保留档**：封面/地图宽800，人物/图鉴/素材宽320，WebP。
原图已于2026-12-22按 Wong 决定删除，书里用的就是压缩版，不要找原图。
本体逐张核对过：字节数与 manifest 登记一致，解码后全部是有效图片。
manifest 里 images[].path 是解码后在书包 zip 里的路径，.b64 去掉后缀即得。

## 怎么恢复一本书

```bash
python3 make-book-package.py books/jindan-yifu   # 生成 jindan-yifu-package.zip
```
然后在小说素材空间书架点「导入书包」选这个 zip；或让 Muse 用
putImageBodiesBatch + importBookPackage 接口导入（流程见元信息仓 README）。
导入后用 compareBooks / auditImages 对照：应为16章/55299字/条目182/
Markdown14/地图51地点/图片198，共享编号与共享本体为0。
