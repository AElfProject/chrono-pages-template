# 站点主题与字体来源

为首页、附加页面和书目选择 `pages/chrono/styles/` 下的一份主题。发布时保留整个目录的相对结构，让 CSS 能加载同目录的 `base.css` 和 `fonts/`。在 tbook 生成的书目页面中，将所选样式表放在 tbook 的样式表之后。

| 主题 | 正文 | 标题 | 强调色 |
| --- | --- | --- | --- |
| `nyx.css` | Mona Sans | Mona Sans | 紫色 |
| `cma.css` | Geist | Geist | 黄绿色 |
| `chronoai.css` | Inter | Inter Tight | 蓝色 |

自定义页面可使用 `--bg`、`--fg`、`--muted`、`--accent`、`--panel`、`--line`、`--text-accent`、`--on-accent` 和 `--font`。在深色背景和面板上用 `--text-accent` 写链接。实色按钮用 `--accent` 填充并用 `--on-accent` 写字。书目通过 `--tr-*` 别名采用主题，Lean 验证、无公理、开放问题和书面证明沿用 tbook 的证据色。

主题名称、色值和字体栈取自 Chrono App Template 提交 `344183d29308ca5f6cfd1faf7525b1b0117bbd3b`。 [config.ts](https://github.com/ChronoAIProject/chrono-app-template/blob/344183d29308ca5f6cfd1faf7525b1b0117bbd3b/web/src/config.ts) · [styles.css](https://github.com/ChronoAIProject/chrono-app-template/blob/344183d29308ca5f6cfd1faf7525b1b0117bbd3b/web/src/styles.css) · [corporate.css](https://github.com/ChronoAIProject/chrono-app-template/blob/344183d29308ca5f6cfd1faf7525b1b0117bbd3b/web/src/corporate.css)

`fonts/` 保存源项目锁定的四个 Fontsource Variable 5.3.0 包中的 Latin 正体可变字重 WOFF2 原件及 SIL Open Font License 1.1 文本。其他字符使用各主题的后备字体栈。 [源项目锁文件](https://github.com/ChronoAIProject/chrono-app-template/blob/344183d29308ca5f6cfd1faf7525b1b0117bbd3b/web/package-lock.json)
