# 获取可核查的差异

已提供完整 patch 时直接使用。以下命令供需要导出或排查差异的人选用。在目标仓库根目录运行，只选符合目标范围的一种。没有本地 Git 时，也可使用同一范围的只读版本控制接口或提供的补丁。

| 目标 | Git 示例 |
| --- | --- |
| 已暂存，包括首次提交前 | `git diff --cached --no-ext-diff --no-textconv --find-renames --submodule=short --` |
| 已跟踪文件的未暂存变化 | `git diff --no-ext-diff --no-textconv --find-renames --submodule=short --` |
| 两个指定版本的净差异 | `git diff --no-ext-diff --no-textconv --find-renames BASE HEAD_REF --` |
| 从共同祖先到目标分支 | `git diff --no-ext-diff --no-textconv --find-renames BASE...HEAD_REF --` |
| 单个普通提交或根提交 | `git show --format= --patch --no-ext-diff --no-textconv --find-renames REV --` |

将 `BASE`、`HEAD_REF` 和 `REV` 换成相应引用。合并提交先确定比较哪个父提交。例如明确以第一父提交为准才比较 `REV^1` 与 `REV`。仅在需要区分状态时用 `git --no-optional-locks status --short`。未跟踪文件不会出现在普通的未暂存差异中。

## 信息缺口

- 同一路径有多层改动时，可用 `git show :path/to/file` 查看索引版本，`git show REV:path/to/file` 查看指定版本。读取磁盘文件得到的是当前工作区内容。对比暂存变更时，旧版通常来自 HEAD，新版来自索引。首次提交前没有 HEAD。
- 输出被截断时，按相同基准缩小到文件或片段。单行大配置可只读比较对应版本的结构。核对命令是否成功、有没有漏掉文件或关键行。工具省略、权限失败和引用缺失都不能证明范围为空。
- 粘贴或上传补丁前检查密钥、用户数据和私有内容。导出文本时注意终端编码，保留路径、文件头、增删标记和必要上下文。乱码时核实编码，避免按错误文本推断变化。

参阅 [git diff](https://git-scm.com/docs/git-diff) 和 [Git 版本语法](https://git-scm.com/docs/gitrevisions)。
