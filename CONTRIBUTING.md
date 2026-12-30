# 验证与发布

每个插件单独维护版本。市场默认跟踪 `main`，用户刷新即可取得主分支内容。请先在分支或本地验证，合并时保持主分支可安装。

## 本地验证

使用 Python 3.10 或更新版本，以及支持插件管理的 Codex CLI。持续集成所用的 CLI 版本见 [工作流](.github/workflows/marketplace.yml)。在仓库根目录执行以下命令。

```sh
python3 scripts/validate.py
```

在 Windows 上可将 `python3` 换成 `python`。脚本在临时 `CODEX_HOME` 中注册本地市场、安装插件、核对版本和启用状态，再用 Codex App Server 检查技能是否从对应安装目录加载。验证不会请求模型生成回答。修改技能规则后，请另按该技能的回归用例确认输出。

## 维护插件

1. 在 `plugins/<插件名>/` 中维护插件。新增插件时同步更新 [市场清单](.agents/plugins/marketplace.json) 和首页。插件目录名称须与清单中的名称一致。
2. 更新插件时同步修改 `plugin.json` 与 `.codex-plugin/plugin.json` 中的版本和公共元数据。使用稳定版本号 `X.Y.Z`。保留插件内的许可证副本，保证单独分发 ZIP 时仍包含许可文本。
3. 检查发布范围，不要加入私人邮箱、凭据或内部样本。确认第三方素材的许可和署名。将变更提交到分支，检查 PR 或主分支验证结果。

## 发布单个插件

在准备发布的已验证提交上创建带说明的标签。标签格式为 `<插件名>-v<版本号>`，标签说明会作为 GitHub Release 正文。以下以一个后续版本为例，请按实际版本替换。

```sh
python3 scripts/validate.py conventional-commit-cn-v1.1.5
git tag -a conventional-commit-cn-v1.1.5 -m "说明该版本的用户可见变化"
git push origin refs/tags/conventional-commit-cn-v1.1.5
```

标签推送会再次验证市场和版本。通过后，GitHub Actions 从该标签对应的插件目录生成单插件 ZIP 和 SHA-256 校验文件，并创建 Release。核对 Release 和附件后，再用独立的 Codex 配置目录按[首页](README.md)测试 GitHub 安装与升级。
