# Cursor Auto Tasks 使用说明

## 已包含内容

- Workflow: `.github/workflows/cursor-auto-tasks.yml`
- Prompt 模板目录: `.github/prompts/`
  - `research.md`
  - `aigc.md`
  - `repro.md`
  - `job.md`

## 配置步骤

1. 在 GitHub 仓库设置 `Settings -> Secrets and variables -> Actions`。
2. 新建仓库 Secret：`CURSOR_API_KEY`。
3. 确保默认分支名称和 workflow 中 `base_branch` 一致（默认 `main`）。

## 触发方式

- 定时触发：每天北京时间 09:00（UTC 01:00）
- 手动触发：`Actions -> cursor-auto-tasks -> Run workflow`
  - `task_type`: `research` / `aigc` / `repro` / `job`
  - `base_branch`: 目标分支（默认 `main`）

## 输出与交付

- Agent 仅会根据 prompt 修改 `outputs/` 下文件。
- 如果有变更，workflow 会自动：
  - 创建分支 `auto/<task_type>-时间戳`
  - 提交变更
  - 自动发起 Pull Request

## 常见问题

- 报错 `CURSOR_API_KEY 未配置`：检查 Secret 是否配置正确。
- 没有 PR：说明本次运行没有产生文件变更。
- 任务类型不存在：检查 `.github/prompts/<task_type>.md` 是否存在。
