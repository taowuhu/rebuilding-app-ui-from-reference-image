![从山景页面参考图到代码实现，再到可点击的手机界面](assets/banner.webp)

# Rebuilding App UI From Reference Image — V2.1.1

把**已提供的页面图片 / 设计稿**还原为真实、可维护、可交互的 App UI。适用 React、Vue、HTML/CSS、UniApp 等现有工程；不预设行业或特定角色设计。

## 何时用

- 有图片，要做完整页面、多个页面或 UI 修复。
- 已有 React 页面，要迁移到 Vue3 / UniApp 并保持原设计。
- 已有 UI 和参考图，想要进行视觉 QA / 回归测试。
- 只有初步想法、需要设计新页面或重新梳理流程时，先用 [App 设计 Skill](https://github.com/taowuhu/app-idea-to-design)。纯后端问题交给现有工程流程处理。

## 安装

```bash
npx -y skills add taowuhu/rebuilding-app-ui-from-reference-image --skill rebuilding-app-ui-from-reference-image
```

## 最快开始

1. 放置整个 `rebuilding-app-ui-from-reference-image` 文件夹到 Codex 可读取的技能目录，或在项目中直接要求 Codex 读取 `SKILL.md`。不同工具的安装目录可能不同，遵循其实际说明。
2. 提供设计图、可用独立图片素材和现有代码仓库；如有多页，尽量标注页面与路线对应关系，无法确认的由 Agent 扫描工程后标记 `UNKNOWN`。
3. 复制 [使用指令_图片到代码.md](使用指令_图片到代码.md) 的提示词。
4. 要求 Codex 先产出简要页面/素材映射，再实现整页、运行实际画面、截图对比与交互测试。

## 实际执行重点

- 多页面批量制作：先两张代表页**校准**，随后继续剩余页面；不能只做两张就报告全部完成。
- 图片切分：全页设计图、真实独立素材、可交互 UI 需要区分；不能假装从扁平截图裁出了完整透明角色。
- 保留 Auth、Device、路由、状态及已有素材；未经授权不擅自改动。
- 使用[共享交接清单](references/handoff-checklist.md)接收设计。参考图尚未定稿时，可以先做可回退的实现，分别记录运行截图对比和设计确认结果。
- 同一视口或有记录的等价视口进行实际渲染对比。浏览器测试不等于原生 iOS/Android 测试。
- 未执行的检查不能标 PASS。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| `SKILL.md` | 入口、场景、执行门禁及引用指路 |
| `references/input-contract.md` | 输入及更改范围 |
| `references/screen-contract.md` | 多页面映射、交互合同 |
| `references/asset-contract.md` | 原始素材、截图切图与透明层规范 |
| `references/batch-implementation.md` | 整页批量实现与共享组件冻结 |
| `references/framework-checks.md` | React/Vue/UniApp 和平台验证 |
| `references/visual-acceptance-v2.md` | 截图和差异验收 |
| `references/qa-report-template.md` | 按页报告与 PASS/FAIL/BLOCKED |
| `references/eval-cases.md` | 真实任务评测用例（需要执行） |
| `scripts/validate_skill.py` | 本地结构和 Markdown 链接静态检查 |

## 校验

```bash
python scripts/validate_skill.py
```

这只测试 Skill 的静态结构和引用，不测试 Agent 是否真实能复原页面，也不会自动上传 GitHub。

原始公开仓库： https://github.com/taowuhu/rebuilding-app-ui-from-reference-image
