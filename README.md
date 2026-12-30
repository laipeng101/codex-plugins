# Lai Peng · Codex 插件市场

[![验证市场与插件](https://github.com/laipeng101/codex-plugins/actions/workflows/marketplace.yml/badge.svg?branch=main)](https://github.com/laipeng101/codex-plugins/actions/workflows/marketplace.yml)
[![MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

<img src="plugins/conventional-commit-cn/assets/git-commit.png" width="76" align="right" alt="Conventional Commit 生成助手">

**[Conventional Commit 生成助手](plugins/conventional-commit-cn)** 根据 Git 差异生成中文提交信息，支持暂存区、指定版本比较和粘贴的 patch。它只读分析变更，不会替你暂存、提交或推送。

## 安装

请使用支持 `codex plugin add` 的 Codex CLI，并确保 Git 可以访问 GitHub。复制以下命令到终端，依次执行。

```sh
codex plugin marketplace add laipeng101/codex-plugins
codex plugin add conventional-commit-cn@laipeng101
```

重启正在运行的 Codex，在新对话中选择「Conventional Commit 生成助手」，或输入以下请求。

> $conventional-commit 根据暂存区的 Git diff 生成一条中文提交信息。

也可以粘贴 diff。比如仅在 README 中添加了测试命令说明，可能得到 `docs: 补充测试命令说明`。

## 升级

先刷新 GitHub 市场，再从更新后的市场安装插件。最后一条命令用于核对版本和启用状态。

```sh
codex plugin marketplace upgrade laipeng101
codex plugin add conventional-commit-cn@laipeng101
codex plugin list --marketplace laipeng101 --json
```

确认 `installed` 和 `enabled` 均为 `true`，再新建对话。可在 [Releases](https://github.com/laipeng101/codex-plugins/releases) 核对发布版本并下载单插件 ZIP。市场默认跟踪仓库的默认分支。

如果曾从 `commit-cn-local`、个人云端或其他来源安装同名插件，先确认来源。不同来源使用独立的插件 ID。切换到本市场后，请在插件管理中停用原副本，以免重复加载。

## 卸载

```sh
codex plugin remove conventional-commit-cn@laipeng101
```

不再使用这个市场时，另行执行 `codex plugin marketplace remove laipeng101`。

## 维护与许可

- [市场配置](.agents/plugins/marketplace.json) · [验证与发布](CONTRIBUTING.md) · [反馈问题](https://github.com/laipeng101/codex-plugins/issues)
- 仓库原创内容采用 [MIT 许可](LICENSE)。插件图标另按 [CC BY 3.0](plugins/conventional-commit-cn/README.md#许可与署名) 分发。
