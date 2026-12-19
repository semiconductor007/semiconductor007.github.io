# semiconductor007 的个人主页

[在线访问](https://semiconductor007.github.io/) · [项目](https://semiconductor007.github.io/projects.html) · [博客](https://semiconductor007.github.io/blog.html) · [简历](https://semiconductor007.github.io/resume.html)

GitHub Pages 从 main 分支根目录发布。网站无需服务器、密钥或第三方依赖。

在 _src/content.py 中维护展示项目和文章，文章第一项对应项目列表下标，从 0 开始。文章正文使用 HTML，仅放入准备公开的内容。首页文案在 _src/home.html，导航模板在 _src/layout.html，简历与页面组合在 _src/build.py。像素图和交互在 site.js，配色及打印布局在 style.css。

运行 `python3 -B _src/build.py` 重新生成静态页面，打开 index.html 预览。将源码和生成的 HTML 一起提交到 main 即可自动部署。
