# 用 Chrono Pages 发布项目官网

通过 GitHub 的 **Use this template** 创建仓库时，站点配置、示例书和 Chrono Pages 层已经就位。已有书库可在其 tbook 支持自定义首页、样式表及目录挂载后安装此层。

```sh
./tbook template install chrono-pages --source https://github.com/AElfProject/chrono-pages-template.git
```

通过 `template install` 安装时，层提供 `pages/chrono/`、`docs/layer-chrono-pages/` 和层元数据。每个项目在自己的 `site.toml` 选择要发布的页面，并通过 `static/site-theme.css` 选择样式。维护者可用 `./tbook template status --layer chrono-pages` 查看版本，用 `./tbook template update --layer chrono-pages` 升级这一层。层发行标签的格式为 `chrono-pages-v<版本>`。

## 设置首页和挂载目录

把下列字段合并到 `site.toml` 的现有表中。示例首页使用 `pages/chrono/home.html`。要定制首页，可以把它复制到项目自己的 `site/home.html`，再将 `homepage` 指向该文件。

```toml
[site]
homepage = "pages/chrono/home.html"
stylesheet = "site-theme.css"

[site.mounts]
project = "pages/chrono/public"
styles = "pages/chrono/styles"
```

`homepage` 和挂载源相对于仓库根目录。`stylesheet` 相对于发布站点的根目录。图书目录的标题和说明分别在 `[site.title]` 与 `[site.tagline]` 设置。

| 发布路径 | 来源 |
| --- | --- |
| `./` | `[site].homepage` 指定的 HTML，发布为 `index.html` |
| `project/guide/` | `pages/chrono/public/guide/index.html` |
| `styles/` | `pages/chrono/styles/` |
| `site-theme.css` | 项目自己的 `static/site-theme.css` |
| `library/` | tbook 生成的图书目录 |

创建 `static/site-theme.css`，写入下列内容。将 `chronoai` 换成 `nyx` 或 `cma` 即可选用其他配色和字体。

```css
@import url("styles/chronoai.css");
```

`static/` 中的文件复制到站点根目录，因此该 CSS 用 `styles/chronoai.css` 导入主题。首页用 `site-theme.css` 加载样式，`project/guide/` 用 `../../site-theme.css`。生成的书目和书籍入口通过 `[site].stylesheet` 加载同一文件。在自定义首页中用 `library/` 链接书目，用挂载名加 `/` 链接附加页面。这样链接在 `/<repo>/` 下也能打开。

## 挂载 SDK 文档

以 Nyx Assistant SDK 为例，在站点构建之前运行 SDK 的 `npm run build:site`。假设产物位于仓库根目录下的 `site/dist/`，将下面一行加到现有的 `[site.mounts]`。

```toml
sdk = "site/dist"
```

在自定义首页用 `sdk/` 指向文档。SDK 的 HTML、脚本和样式应使用能在该挂载路径下解析的资源链接。

## 构建和发布

```sh
./tbook build site
./tbook serve
```

站点输出在 `_site/`。打开首页、`project/guide/` 和 `library/`，检查导航及样式。在 GitHub 仓库设置中将 Pages 的 Source 设为 **GitHub Actions**，使用仓库的 Pages 工作流部署。
