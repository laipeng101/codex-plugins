# Conventional Commit 生成助手

根据粘贴或上传的 Git 差异、宿主获准读取的版本控制数据，生成一条可直接使用的提交信息。未指定范围且能访问本地仓库时默认使用暂存区。也可单独询问类型、范围和兼容性。

本插件只提供技能，不附带仓库连接或执行服务。生成提交信息不会修改仓库或创建提交。缺少有效差异时会说明需要补充的内容。

默认使用自然的中文标题，多个独立结果用带动态标签的正文补充。可按用户选择和项目规范调整语言与格式。

- [生成规则](skills/conventional-commit/SKILL.md)
- [输入与排障](skills/conventional-commit/references/INPUT_GUIDE.md)
- [回归用例](skills/conventional-commit/references/EVALUATION.md)
- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/zh-hans/v1.0.0/)

## 许可与署名

插件的原创内容按 [MIT 许可](LICENSE) 分发。[安装与升级说明](https://github.com/laipeng101/codex-plugins#安装)。

图标 `assets/git-commit.png` 使用了 Jason Long 设计的 [Git Logo](https://git-scm.com/community/logos)，并添加了背景与消息气泡。图标按 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) 分发。Git 及其标志是 Software Freedom Conservancy 的商标。本插件独立开发，与 Git 项目无隶属关系。
