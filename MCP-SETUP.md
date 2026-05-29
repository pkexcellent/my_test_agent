# MCP 工具暴露指南

本项目已配置为 MCP（Model Context Protocol）工具，可被 Copilot Agent 直接调用。

## 工具列表

| 工具名 | 功能 | 示例 |
|------|------|------|
| `wiki_search` | 搜索 Confluence wiki | `wiki_search "FITS"` |
| `wiki_page` | 获取 wiki 页面内容 | `wiki_page 394552111` |
| `jira_issue` | 获取 Jira issue | `jira_issue AIM-1234` |
| `jira_jql` | 执行 Jira JQL 查询 | `jira_jql "project = ENG ORDER BY created"` |
| `github_repo` | 获取 GitHub 仓库信息 | `github_repo owner repo-name` |
| `github_prs` | 列出开放的 PR | `github_prs owner repo-name` |
| `github_file` | 获取 GitHub 文件内容 | `github_file owner repo-name path/to/file main` |
| `local_git_commits` | 查看本地 git commits | `local_git_commits /path/to/repo 20` |
| `local_git_show` | 显示单个 commit | `local_git_show /path/to/repo <sha>` |
| `local_git_file` | 从本地 git 获取文件 | `local_git_file /path/to/repo main path/to/file` |

## 在 VS Code 中启用

### 方法 1：自动配置（推荐）
本项目已在 `.vscode/settings.json` 中配置。打开项目后 Copilot 会自动识别这些工具。

### 方法 2：手动配置
如果自动配置不生效，按以下步骤手动启用：

1. 打开 VS Code 设置（CMD+,）
2. 搜索 `mcp.servers`
3. 在 settings.json 中添加：
```json
{
  "mcp": {
    "servers": {
      "my-agent-mcp": {
        "command": "python3",
        "args": [
          "/Users/kpeng204@cable.comcast.com/kpeng/workspace/tmp/my_projects/my_agent/mcp/bridge-router.py"
        ]
      }
    }
  }
}
```

## 环境变量要求

确保这些环境变量已设置（在 `.env` 或 shell 中）：

- `ATLASSIAN_WIKI_BASE_URL` - Confluence wiki 地址
- `ATLASSIAN_JIRA_BASE_URL` - Jira 地址
- `ATLASSIAN_AUTH_MODE` - 认证模式（basic 或 bearer）
- `ATLASSIAN_WIKI_EMAIL` / `ATLASSIAN_WIKI_API_TOKEN` - Confluence 认证
- `ATLASSIAN_JIRA_EMAIL` / `ATLASSIAN_JIRA_API_TOKEN` - Jira 认证（如果不同）
- `GITHUB_TOKEN` - GitHub 令牌
- `GITHUB_HOST` - GitHub 企业版 host（可选）
- `LOCAL_GIT_FALLBACK_REPO` - 本地 git 备份路径（可选）

详见 [.env.example](.env.example)

## 在 Copilot 中使用

### 快速示例
打开任意项目，在 Copilot Chat 中：

1. 切换到 Agent 模式
2. 输入：
```
请根据这个 wiki 需求改代码：
wiki_link: https://freewheel.atlassian.net/wiki/spaces/DV/pages/394552111/Supporting+Contextual+Audience+in+IDS+FITS
optional_scope: src, tests
optional_constraints: 保持接口向后兼容
```
3. Agent 会自动调用工具链来拉取 wiki、分析需求、修改代码

### 使用预置模板
项目内已有 `prompts/wiki-driven-code-change.prompt.md` 提示模板。

打开 Copilot Chat 时选择此模板，然后输入 wiki_link 即可启动自动流程。

## 故障排除

### 工具不可见
- 确认 Python 3.11+ 已安装
- 检查 `.env` 中的认证信息是否有效
- 重启 VS Code 和 Copilot Chat

### 认证失败
- 验证 wiki/jira/github 令牌未过期
- 如果使用企业版，检查 base URL 是否正确
- 对 Jira 来说，`HTTP 404` + `Issue Does Not Exist` 通常表示鉴权已成功，但 issue key 不存在或无权限
- 查看 [README.md](README.md) 的认证说明

### 本地 git 备份不工作
- 确认 `LOCAL_GIT_FALLBACK_REPO` 指向有效的 git 仓库
- 检查仓库中 `.git` 目录存在
