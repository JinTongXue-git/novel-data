# 原空间 API 目录摘要（apicatalog，2026-12-21 只读调用）

共 47 条目录项（部分合并条目如 createFeature/updateFeature/deleteFeature）。分组：快速查询、归档、条目增删改、书架、章节、图片、导出备份、维护补齐、世界地图。

通用软件功能：searchAtlas、apiCatalog、listBooks、listInspirations、getBook、getImagePipeline、setArchived、create/update/deleteEntity、bulkCreateCharacters、moveInspiration、create/update/duplicate/deleteBook、writeChapter、reorderChapters、saveReadingProgress、generateImage、uploadImage、registerImageVariants、exportBook、exportManuscript、listWritingPrompts、renameSettingCategory、地图类（getMaps/createMap/getMap/feature增删改/writeChapterState/章节路线/素材使用/快照/备份）。

一次性/本书专属（干净书架应删除）：completeAtlasData、seedAtlasesAndMap、organizeSettingsAndSeedCultivation、seedWritingPrompts（种子内容）、resetCharactersForRewrite、regenerateAtlasImages、mergeMapSettingsOutline、applyLuoxiaFrontRevision、applyTechniqueGradeLadder、resetMap（恢复本书初始地点）。另 list_actions 中还有 apicatalog 未收录的：addBackupSnapshotImage、cleanupLegacyMapChapters、createChapter 等地图细项、repairWipedFeatureNames 等。
