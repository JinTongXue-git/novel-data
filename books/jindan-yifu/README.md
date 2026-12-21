# 《金丹遗府》数据包（第一份，2026-12-21 组装）

只读原小说素材空间（xiao-shuo-su-cai-kong-jian，bookId=1）组装，未修改原空间。

## 文件
- `manifest.json`：schemaVersion=1、bookUuid、导出时间、各类条目数量、图片数量与字节、文件 sha256、缺失项
- `book.json`：书基本信息（含封面引用）
- `entities.json`：全部模块记录按 kind 分组（157 条：人物33、法宝图鉴22、传承图鉴18、植物/符箓/丹药/宗门图鉴各12、功法图鉴11、大纲9、设定7、伏笔6、时间线1、关系1、map_repair_marker 1；章节0）
- `maps.json`：2 张地图（主世界43地点、落霞秘境8地点）、快照引用、3 份备份清单、图片管线状态
- `images-manifest.json`：133 条图片引用（imageKey、thumb/medium/original 相对 URL、blur、引用者）
- `writing-prompts.json`：本书专用写作提示词 33 条
- 上一级 `../shelf.json`：灵感池（空）+ 通用写作提示词 29 条 + 分类说明

## 关键验证结论
1. **图片文件本体拿不到**：现有动作只给 imageKey、`./blobs/...` 相对 URL 和 blur 占位 data URI；没有下载/导出图片文件的动作。133 张图原图约 103.9MB、中图 26.4MB、缩略图 5.8MB，全部已优化，但本体不在数据包里。导入新空间前必须先给原空间补图片导出动作（或新空间能按 key 跨空间取图——未验证）。
2. **SVG 地图元数据不在服务端数据里**：getmap 只返回地点/章节/连线/三态；getbackup 的 clientManifest 只有计数（素材86/散布2833/锚点103）和 `client/src/assets/*.webp` 路径引用。SVG 元数据与地图相片底图、地点小图、人物小人在客户端代码/assets 中，本数据包不完整包含，须从文件仓库（软件代码）侧补齐或先把元数据迁入服务端。
3. **章节为 0**：当前空间内正文已删（重写前状态），数据包无章节正文；旧稿在别处备份，不在本包。
4. getbook 不返回素材/审稿/发布/批注/版本/阅读进度等 kind（当前为空或不暴露），entities 中无此类记录；导入时按空处理。
5. 写作提示词 bookId 全为 null，通用/本专用靠 category/tags/source 区分（id258 混在通用分类，靠 source 判为本书专用）。

## 导入注意
- 记录 id 是原空间数字 id，导入时须做旧→新 id 映射（关系、地图引用）；bookUuid 为本包新生成的稳定标识。
- 图片与 SVG 缺失项补齐前，导入的书会有破图、地图无底图/SVG 构图。
