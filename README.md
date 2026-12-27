# 科学可视化套件（数学 · 物理 · 化学）

> 307 个交互式可视化工具，覆盖小学到高中（数学延伸到大学）。每一个都能在浏览器里直接打开、拖动、实验；全部 307 个工具（数学 212 + 物理 51 + 化学 44）都附带「📖 实验讲解」。  
> 方法论来自 [math-viz-kit](https://github.com/edu-ai-builders/math-viz-kit)，本次扩展了物理与化学，并把三门学科整合为**一套统一套件**。

---

## 快速开始

双击 **`启动课堂.bat`**（推荐：自动用 Chrome/Edge 以独立窗口打开总目录），或直接双击 **`总目录.html`** — 即可浏览全部 307 个工具。支持 **📚 按教材选课**（人教版册 → 章 → 节）与 **🔍 全部工具** 两种视图；所有工具卡片上都带 **📖 讲解** 标签。每个工具右下角有 **🎬 课堂模式** 一键投屏（全屏 / 讲解开关 / 复位 / 退出）。

> **直接下载（不用自己构建）**：到 [Releases](https://github.com/yuan-Sec/stem-viz-kit/releases/latest) 下载：
> - **Windows**：`StemVizKit-1.4.0-win-x64.exe`（单文件约 78 MB，双击直接运行）或 `StemVizKit-1.4.0-win-x64.zip`（便携目录，解压后双击 `StemVizKit.exe`）
> - **macOS 11+**：`StemVizKit-1.4.0-mac-arm64.dmg`（Apple Silicon）/ `StemVizKit-1.4.0-mac-x64.dmg`（Intel），或同名 zip（拖拽安装，首次打开需右键→「打开」）
> - **Android**：`StemVizKit-1.4.0.apk`（约 2.2 MB，同已入库：[`release/StemVizKit-1.4.0.apk`](release/StemVizKit-1.4.0.apk)）

老师第一次用：看根目录 **`教师快速上手.md`**（1 页纸，60 秒上手）。

无需安装任何软件，无需服务器，**零外部依赖**（不请求任何网络字体/脚本，断网也能秒开）。Windows 双击 `启动课堂.bat`；macOS / Linux 运行 `启动课堂.sh`。

> **在线体验（GitHub Pages）**：<https://yuan-sec.github.io/stem-viz-kit/> —— 纯静态托管，打开即用；根目录 `index.html` 会自动跳到 `总目录.html`。

---

## 界面预览

| 总目录 · 按教材选课 | 课堂模式（投屏） | 实验讲解四栏 |
|---|---|---|
| ![总目录](build/shots/new/v13_catalog.png) | ![课堂模式](build/shots/new/classroom.png) | ![实验讲解](build/shots/new/math_explain_primary.png) |

| 圆柱与圆锥实验室（小学） | 凸透镜成像规律实验室（初中物理） | 化学平衡移动实验室（高中化学） |
|---|---|---|
| ![圆柱与圆锥](build/shots/new/v13_p_cylcone.png) | ![凸透镜成像](build/shots/lens.png) | ![化学平衡](build/shots/eq.png) |

---

## 桌面版与手机版（打包产物）

仓库自带三套离线打包脚本，产物均为单文件夹/单文件，无需联网、无需安装依赖：

| 端 | 构建入口 | 产物 | 说明 |
|---|---|---|---|
| Windows | `desktop/build-exe.ps1`（便携目录）；electron-builder `portable` 目标（单文件 EXE） | `StemVizKit-1.4.0-win-x64.exe`（单文件，约 78 MB）；`StemVizKit-1.4.0-win-x64/`（含 `StemVizKit.exe`）+ 同名 zip | Electron 33；Win10/11 x64；`总目录.html` + 307 个工具内置在 `resources/app/site`；点「▶ 上课」/「↗」/ 数学连接会弹新窗口；F11 全屏；单文件版启动时自解压到临时目录（已在本机实机冒烟：307 张卡片 + 新窗口工具 + 课堂模式） |
| Android | `android/build-apk.ps1` | `StemVizKit-1.4.0.apk`（约 2.3 MB） | 原生 WebView 壳，**零权限**（不申请 INTERNET）；minSdk 21 / targetSdk 34；首次启动把内置 `www.zip` 解压到应用私有目录后加载；返回键回退、课堂模式全屏走沉浸式 |
| macOS | `desktop/build-mac-cross.py`（WSL/Linux 交叉组装）；`.github/workflows/mac-build.yml`（原生构建）；`.github/workflows/dmg-build.yml`（下载 zip → macOS runner 解包验签 + 原生冒烟 → `hdiutil` 生成 DMG → 上传） | `StemVizKit-1.4.0-mac-arm64.dmg` / `-mac-x64.dmg`（拖拽安装，含 Applications 快捷方式）；`StemVizKit-1.4.0-mac-arm64.zip` / `-mac-x64.zip` | Electron 33；最低 **macOS 11 Big Sur（2020）**，覆盖 12 / 13 / 14 / 15 / 26 等后续版本；ad-hoc 签名（未公证），首次打开需右键 →「打开」，或终端执行 `xattr -dr com.apple.quarantine StemVizKit.app` |

- Windows 构建前提：Electron win32-x64 解压目录（`-ElectronDist`，默认 `H:\teleagent\.temp\electron`）与可选的 `rcedit`（写 exe 图标/版本信息）。
- Android 构建前提：JDK 17 + Android build-tools 34（aapt2 / aapt / d8 / zipalign / apksigner）+ `android.jar`（`-ToolsRoot`，默认 `H:\teleagent\.temp\apk-tools`），不需要 Gradle / Android Studio。
- APK 使用仓库内 `android/debug.keystore` 签名（可直接安装；若要上架应用商店，请换成自己的正式发布密钥并升级 versionCode）。
- Android 兼容：Android 5.0+，需要系统 Android System WebView 为较新版本（Chrome 80+ 内核）；Windows 10 1809+ / 11 x64。
- macOS 构建：当前 Release 的 macOS 两个包由 `desktop/build-mac-cross.py` 在 WSL/Linux 上用官方 Electron 33.2.0 darwin 包交叉组装：重命名 App/4 个 Helper、改 Info.plist（`com.yuansec.stemviz`）、内置 `Resources/app`，用 rcodesign 做 bundle 递归 ad-hoc 签名（主程序 / Helper / Framework / dylibs 均已签名，CodeResources 封存 307 个工具 + 总目录共 308 个站点文件），zip 保留 14 个符号链接与可执行权限。`.github/workflows/mac-build.yml` 提供 `workflow_dispatch` 原生重建路径（@electron/packager + codesign + `STEM_SMOKE=1` 冒烟 + 上传 Release），可在 Actions 页手动触发。项目没有 Apple 开发者证书，无法公证，首次启动需按上表放行。**已在 GitHub Actions 的 macOS runner 上实测**：`ditto` 解包两架构 zip 后 `codesign --verify --deep --strict` 全部通过；原生架构（Apple Silicon）启动并 `STEM_SMOKE=1` 检查总目录 307 张卡片通过；DMG 由 `hdiutil` 制作并通过 `hdiutil verify`。Intel 包通过同一签名校验，未在 Intel 真机启动测试。

---

## 工具总览

| 学科 | 学段 | 数量 | 典型主题 |
|------|------|------|---------|
| 数学 | 小学 | 96 | 人教版 1–6 年级 95 个单元逐单元覆盖：加减法、乘法口诀、分数、小数、面积、时间、方程、因数与倍数、圆、圆柱与圆锥、比例…… |
| 数学 | 初中 | 33 | 函数、方程、几何、勾股、概率、平面直角坐标系、二元一次方程组、整式与因式分解、分式、二次根式、四边形、一元二次方程、投影与视图 |
| 数学 | 高中 | 39 | 三角、导数、数列、圆锥曲线、向量、空间向量与立体几何、随机变量及其分布 |
| 数学 | 大学 | 44 | 极限、积分、线性代数、概率论、微分方程 |
| 物理 | 初中 | 23 | 声、光、热、力、压强、浮力、功与功率、电路、电功率、电与磁、热机与效率、家庭电路、电磁波与信息传递、能源与可持续发展 |
| 物理 | 高中 | 28 | 直线/平抛/圆周运动、牛顿定律、机械能、动量、简谐、机械波、电场、磁场、电磁感应、交变电流、气体、全反射、光电效应、原子能级、运动的描述、受力分析、静电场能量、电路及其应用、电磁感应初步、电磁振荡与电磁波、传感器、分子动理论、热力学定律、原子核 |
| 化学 | 初中 | 17 | 三态变化、空气与氧气、电解水、碳和碳的氧化物、燃烧、质量守恒、溶液与溶解度、pH、酸、盐和化肥、金属活动性、化学方程式、化学与生活（营养素与材料） |
| 化学 | 高中 | 27 | 物质的量、氧化还原、离子反应、元素周期律、化学键与分子结构、钠/铝/铁、反应热与盖斯定律、反应速率、化学平衡、电离平衡、盐类水解、沉淀溶解平衡、原电池、电解池、电子排布、硫氮硅、化学反应与能量、有机化合物、资源与环境、晶体结构、同分异构、烃、烃的衍生物、生物大分子、合成高分子 |
| **合计** | | **307** | 数学 212 · 物理 51 · 化学 44 |

每个工具均为单 HTML 文件，内联 CSS/JS + Canvas 2D。全部 307 个工具（物化 95 + 数学 212）在页面底部都有一块可折叠的 **「📖 实验讲解」**（默认展开），包含 **原理 / 操作与观察 / 结论 / 易错点** 四栏。

---

## 目录结构

```
stem-viz-kit/
├── 启动课堂.bat                # Windows 一键启动器（Chrome/Edge app 模式打开总目录）
├── 启动课堂.sh                 # macOS / Linux 一键打开总目录
├── LICENSE                     # MIT 许可证
├── index.html                  # GitHub Pages 入口（自动跳转到 总目录.html）
├── .nojekyll                   # Pages 原样托管（不走 Jekyll）
├── release/StemVizKit-1.4.0.apk # Android 安装包（与 Release 资产同一文件）
├── .github/workflows/smoke.yml # CI：静态校验 + 目录一致 + 全量运行时冒烟
├── 教师快速上手.md             # 一页纸使用说明
├── 总目录.html                 # 统一入口（脚本自动扫描 meta 生成；含按教材选课）
├── 数学/                       # 212 个工具（原 127 + 按教材补齐 85）
│   ├── 小学/ (96)  初中/ (33)  高中/ (39)  大学/ (44)
├── 物理/
│   ├── 初中/ (23)   高中/ (28)
├── 化学/
│   ├── 初中/ (17)   高中/ (27)
├── system/
│   ├── 元数据标准-v2.md        # 六标签契约 + 学科主题 + 扩展字段 + 数学连接规则
│   ├── 教学法规则库-v1.md      # V1–V8（含物理化学案例）+ S1–S4 学科附加规则
│   └── 跨学科整合说明.md       # 整合架构、补丁清单、数学连接总表、校验记录
├── skills/
│   ├── 科学可视化-skill.md     # 物理/化学 AI 生成技能（EVAL/PRD/CODE/FULL）
│   └── 数学可视化-skill.md     # 原数学生成技能
├── desktop/                    # Windows / macOS 桌面版构建源
│   ├── main.js / package.json  # 主进程：加载 site/总目录.html；新窗口打开工具；F11 全屏
│   ├── build-exe.ps1           # Windows 构建：复制 Electron → 注入 resources/app → 写图标/版本 → 打 zip
│   ├── build-mac-cross.py      # macOS 交叉组装：Electron darwin 包 → 重命名/plist → rcodesign ad-hoc 签名 → 保留符号链接打 zip
│   └── set-icon.js / zip_dir.py / icon.ico / icon.png / 使用说明.txt
├── android/                    # Android APK（原生 WebView 壳，无 Gradle）构建源
│   ├── MainActivity.java       # 首次解压 assets/www.zip；同窗口跳转/返回键/沉浸式全屏/JS 弹窗
│   ├── AndroidManifest.xml     # 包名 com.yuansec.stemviz；minSdk 21 / targetSdk 34；零权限
│   ├── build-apk.ps1           # aapt2 + d8 + zipalign + apksigner 构建脚本
│   ├── pack_www.py             # 打包 总目录.html + 数学/物理/化学 → www.zip
│   ├── res/                    # 图标（自适应 + 传统多密度）
│   └── debug.keystore          # 项目签名密钥（直接安装用；上架商店请换正式密钥）
└── build/                      # 生成器与校验脚本（不参与工具运行）
    ├── common.py               # 统一 CSS / 公共 JS / HTML 模板 / 讲解卡片渲染
    ├── explanations.py         # 物化 70 个老工具的讲解文案（按 path 兜底注入）
    ├── math_explanations.py    # 数学 127 个老工具的讲解文案（四栏）
    ├── mini.py                 # 新工具紧凑模板（stats/controls/canvas/绑定）
    ├── math_primary_lib.py     # 小学数学新工具绘图小助手 + ptool 包装
    ├── textbook_map.py         # 307 个工具的人教版 册/章/节 映射（数学含人教A版 2019）
    ├── inject_classroom.py     # 给数学 127 个工具注入课堂模式（幂等）
    ├── inject_explain.py       # 给数学 127 个工具注入「📖 实验讲解」（幂等）
    ├── build_all.py            # 编译 25 个生成模块 → 180 个 HTML（物化 95 + 数学补齐 85）
    ├── build_catalog.py        # 扫描 meta 生成总目录（含教材映射字段）
    ├── catalog_template.html   # 目录页模板
    ├── patch_math.py           # 数学副本 meta/PEDAGOGY 补齐
    ├── check_static.py         # 静态校验（契约/映射/链接/目录一致/零外链）
    ├── check_runtime.mjs       # 全量运行时冒烟（加载 + 滑杆 + 按钮 + 异常收集；跨平台）
    ├── phys_*.py / chem_*.py   # 物化工具生成源（含 extra_* 补齐模块）
    ├── math_extra_*.py         # 数学补齐生成源（初中/高中 + 小学一~六年级 p1–p4）
    └── shots/                  # 校验截图
```

---

## 跨学科整合做了什么

1. **统一入口**：`总目录.html` 由 `build/build_catalog.py` 扫描全部 HTML 的 meta 自动生成，按学科/学段/认知/难度筛选，307 个工具一处浏览，并给带讲解的卡片打「📖 讲解」标签。
2. **统一契约**：每个工具都有 6 个 meta 标签（grade/topic/difficulty/priority/cognitive/desc）与顶部 `// PEDAGOGY` 注释。数学副本补齐了原库缺失的 4 个 meta、11 个 PEDAGOGY 注释，并修复了 3 个原库遗留的 JS 语法错误（详见 `system/跨学科整合说明.md`）。
3. **实验讲解**：全部 307 个工具都带 `explain` 四栏（原理 / 操作与观察 / 结论 / 易错点），由 `build/common.py` 的 `explain_html()` 统一渲染成可折叠卡片；物化老 70 个写在生成源的 `explain=dict(...)` 里（`build/explanations.py` 兜底），数学老 127 个写在 `build/math_explanations.py`、由 `build/inject_explain.py` 注入同一套 `.explain` 结构与样式；v1.3 新增的 110 个工具（化学 11、物理 14、数学 85）都直接在生成源里写 `explain=dict(...)`。
4. **显式数学连接**：59 个物理/化学工具底部有「🔗 数学连接」链接，指向套件内对应的数学工具，例如：
   - 平抛运动分解实验室 → 二次函数参数实验室（轨迹是抛物线）
   - 凸透镜成像规律 → 相似三角形缩放器（放大率 = v/u）
   - 盐类水解与溶液酸碱性实验室 → 对数指数函数比较（pH = −lg c(H⁺)）
   - 化学平衡移动实验室 → 单调性与极值实验室（Q 与 K 决定移动方向）
   - 电磁感应实验室 → 一次函数滑杆实验室（E = BLv 是正比例函数）
5. **统一视觉与交互**：同一套暖奶油色板（蓝/青绿/琥珀三强调色）、同一套读数卡/滑杆/按钮/概念反馈组件、同样的移动端适配。
6. **按教材选课**：`build/textbook_map.py` 把全部 307 个工具挂到教材的「册 → 章 → 节」：物理、化学为人教版（高中人教版 2019），数学小学、初中为人教版、高中为人教A版 2019（大学 44 个按「课程 → 知识板块」分组）。总目录「📚 按教材选课」视图：学科 → 学段 → 册 → 章 → 节 → 工具列表（带节名与 📖 讲解 标签）→ ▶ 上课；搜索跨学科、跨册次。**v1.3 起人教版物理（初中 3 册 22 章 + 高中 6 册 27 章）、化学（初中 2 册 12 单元 + 高中 5 册 20 章）、数学（小学 12 册 95 单元 + 初中 6 册 29 章 + 高中 5 册 18 章）每一册每一章都至少有一个工具**；数学各版本教材章节编号略有差异，按知识点名称对照即可。
7. **课堂模式**：全部 307 个工具右下角都有「🎬 课堂模式」：隐藏标题/次要信息、画布加宽、右上角工具栏（📖 讲解开关 / ↺ 复位 / ⛶ 全屏 / ✕ 退出，Esc 退出）；物化由 `common.py` 模板生成，数学由 `inject_classroom.py` 注入同一套代码，讲解按钮在数学工具里同样可用（开关底部的「📖 实验讲解」）。
8. **离线启动器**：根目录 `启动课堂.bat` 自动探测 Chrome/Edge，以 `--app` 独立窗口最大化打开 `总目录.html`，双击即上课；整个文件夹拷 U 盘/一体机即可，免安装免联网。
9. **不破坏原库**：上游 `math-viz-kit` 保持原样；整合与二次开发都在独立的 `stem-viz-kit` 目录完成。

---

## 按教材逐章补齐（v1.3）

用户要求「按教材目录逐章都有，全部补齐」后，对照人教版目录把每一册每一章的空缺都补上了工具：

| 学科 | 补齐前 | 新增 | 补齐后 | 说明 |
|------|--------|------|--------|------|
| 化学 | 33 | 11 | 44 | 初中 第十二单元 化学与生活；必修二 4 章；选必2 第三章 晶体；选必3 五章 |
| 物理 | 37 | 14 | 51 | 九全 4 章（内能的利用、生活用电、信息的传递、能源与可持续发展）；必修一 2 章；必修三 3 章；选必二 2 章；选必三 3 章 |
| 数学 · 初中 | 23 | 10 | 33 | 七下 3 章、八上 3 章、八下 2 章、九上 1 章、九下 1 章 |
| 数学 · 高中 | 37 | 2 | 39 | 选必一 空间向量与立体几何、选必三 随机变量及其分布 |
| 数学 · 小学 | 23 | 73 | 96 | 人教版 1–6 年级 95 个单元逐单元覆盖（新增 73 个工具：五~六年级 25、三~四年级 28、一~二年级 20） |
| **合计** | **197** | **110** | **307** | |

新增工具统一用 `build/mini.py` 紧凑模板生成（与老工具共用 `common.py` 的 CSS/JS/课堂模式/讲解卡片），每个都带四栏 `explain`、至少一个滑杆或按钮交互，并写入 `textbook_map.py` 的册/章/节映射。校验脚本按「学科 → 册 → 章号」逐一检查，物理 22+27、化学 12+20、数学 95+29+18 章（单元）覆盖率 100%。

---

## 设计理念

每个工具背后有三个核心问题：

1. **为什么要可视化？** — 只做"静态图讲不清楚、动态一秒懂"的知识点（V1 动态跃迁）
2. **让大脑做什么？** — 每个工具只承载**一个认知动作**：比较 / 分解 / 变换 / 逼近 / 累积 / 缩放 / 投影 / 模拟（V7）
3. **反馈说什么？** — 不只显示对错，而是揭示规律与守恒量（V8 概念反馈）

物理/化学额外遵循四条学科规则：S1 三重表征（宏观-微观-符号）、S2 量纲与单位、S3 守恒量作为不变量锚点、S4 理想化条件明示。完整版见 `system/教学法规则库-v1.md`。

---

## 用 AI 生成新工具

**物理 / 化学**：使用 `skills/科学可视化-skill.md`

```
/科学可视化
学科: 物理
模式: FULL
知识点: 平抛运动
学段: 高中
数学连接: 二次函数参数实验室
```

**数学**：使用 `skills/数学可视化-skill.md`（原技能，模式相同）

| 模式 | 输出 |
|------|------|
| `EVAL` | 判断是否值得可视化 + 推荐认知动作/交互 + 数学连接建议 |
| `PRD` | 完整设计文档（页面结构、交互、学科内容规格） |
| `CODE` | 可直接运行的 HTML 文件 |
| `FULL` | 三者依次输出 |

也可以直接改生成器（推荐，风格统一）：在 `build/` 的模块里追加一个工具 dict → `python build/build_all.py` → `python build/build_catalog.py`。

---

## 手动新增工具

1. 把 HTML 放到 `{数学|物理|化学}/{学段}/` 下
2. `<head>` 写齐 6 个 meta 标签（见 `system/元数据标准-v2.md`）
3. `<script>` 顶部写 `// PEDAGOGY Vx ...` 注释
4. 物理/化学工具在 `<main>` 末尾加 `.math-link` 指向数学工具（可选）
5. 物理/化学工具建议带 `explain` 四栏讲解（在生成源里写 `explain=dict(...)`，或往 `build/explanations.py` 加条目）
6. 运行 `python build/build_catalog.py` 刷新总目录
7. 运行 `python build/check_static.py` 与 `node build/check_runtime.mjs` 做静态与运行时校验（仓库已配置 GitHub Actions `smoke` 工作流自动执行）

---

## 技术规格

- **技术栈：** 原生 HTML + CSS + JavaScript（Canvas 2D / SVG），零构建工具、零运行时依赖
- **字体：** 系统无衬线字体（优先 Noto Sans SC / 微软雅黑），不加载外部字体，离线秒开
- **兼容性：** 任何现代浏览器，含手机浏览器（375px 无横向滚动条）
- **生成器：** Python 3（仅标准库），`build/*.py`
- **校验：** `python build/check_static.py` 验证六标签（且处于规定枚举）、PEDAGOGY 注释、`explain` 四栏、课堂模式均 307/307，59 条数学连接全部可达，307/307 教材映射，总目录与源文件一致，工具页 0 外部请求；`node build/check_runtime.mjs` 自动探测 Chrome/Edge/Chromium，默认三科 307 个工具逐个加载 + 滑杆 min/中/max + 点击全部按钮，捕获 JS 异常与 console.error：**307/307 通过，0 运行时异常**（v1.4 于 2026-12-27 全量复跑确认）；CI 见 `.github/workflows/smoke.yml`

---

## 更新日志

| 版本 | 日期 | 主要内容 |
|---|---|---|
| v1.4 下载 | 2026-12-27 | 新增 Windows 单文件 EXE（electron-builder portable，77.5 MB）与 macOS DMG（arm64 106.7 MB / x64 113.7 MB）；macOS runner 实测：`codesign --verify --deep --strict` 通过 + 原生架构 307 卡片冒烟通过 + `hdiutil verify` 通过 |
| v1.4 打包 | 2026-12-27 | 新增 `desktop/`（Electron 33 便携版：`StemVizKit.exe` + win-x64 zip）与 `android/`（WebView APK：`StemVizKit-1.4.0.apk`，约 2.3 MB），构建脚本与图标入仓；EXE 实机 CDP 冒烟通过，APK 通过签名/对齐/结构校验 |
| v1.4 | 2026-12-27 | 全量运行时冒烟复跑 307/307 通过；统一 104 个 v1.3 新工具的 difficulty/cognitive 枚举（易/难→低/高，分析→分解、归纳/分类→比较、表征/空间想象→投影、推断→模拟、推理→分解），总目录筛选对全部工具生效；修复 3 条数学连接断链与 1 处残留 Google Fonts 导入；新增 `build/check_static.py`、CI 工作流、LICENSE、`启动课堂.sh`；`check_runtime.mjs` 改为跨平台、默认三科、失败返回非零退出码；文档统一为 307 口径（小学数学 95 个单元） |
| v1.3 | 2026-12-24 | 按人教版教材逐章补齐 197 → 307 个工具（化学 +11、物理 +14、数学 +85），每册每章至少一个工具；新增「按教材选课」视图 |
| v1.2 | 2026-12-24 | 数学 127 + 物理 37 + 化学 33 整合为 197 个工具的统一套件：统一入口、讲解四栏、59 条数学连接、课堂模式、离线启动器 |

---

## 授权与致谢

本项目以 **MIT License** 发布，见 `LICENSE`。

数学部分的初始版本来自 [edu-ai-builders/math-viz-kit](https://github.com/edu-ai-builders/math-viz-kit)，方法论（V1–V8、六标签 meta、视觉体系、生成技能）全部沿用；该上游仓库目前未声明开源许可证，如将数学部分用于商业再分发，请自行评估并联系原作者确认授权。物理、化学部分与统一目录、跨学科整合、校验工具为新增内容。

---

*版本：v1.4 · 2026-12-27*

> AI生成
