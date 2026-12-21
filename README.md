# 小说数据仓库

书架的全部真实数据。软件规格在文件仓 `novel-bookshelf-space`，交接说明在元信息仓 `wong-muse-handoff`（新 AI 先读那里）。

## 结构

```text
shelf.json                 书架层：灵感池 + 通用写作提示词
books/
  jindan-yifu/             《金丹遗府》数据包
    manifest.json          版本、UUID、数量、校验、缺失项
    book.json              书基本信息
    entities.json          设定/人物/关系/大纲/章节/七类图鉴/伏笔/时间线等
    maps.json              地图/地点/章节位置/连线/三态/快照引用
    images-manifest.json   图片引用清单（本体缺失，见 manifest）
    writing-prompts.json   本书专用提示词
    README.md              数据包说明
import-packages/           可直接喂给 importShelf / importBookPackage 的组装包
```

## 恢复

干净书架空间里：先 importShelf 导入 `import-packages/shelf-package.json`，再 importBookPackage 导入 `import-packages/jindan-yifu-package.json`，核对数量与 manifest 一致。

已知缺口：133 张图片只有引用无本体、快照图 10 格、地图备份 payload、SVG 元数据本体未随包（原空间未暴露），详见书包 manifest。
