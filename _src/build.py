from pathlib import Path
from content import projects, posts

root = Path(__file__).resolve().parent.parent
layout = (root/'_src/layout.html').read_text()
nav = dict(index='首页', projects='项目', blog='博客', resume='简历')
base = 'https://github.com/semiconductor007/'

def page(name, tab, title, desc, main):
    links = ''
    for url, label in nav.items():
        active = ' aria-current="page"' if url == tab else ''
        links += f'<a href="{url}.html"{active}>{label}</a>'
    html = layout.replace('@title', title).replace('@desc', desc).replace('@nav',links).replace('@main',main)
    (root/f'{name}.html').write_text(html)

def art(i):
    return f'<div class="art a{i}"><canvas width="80" height="54" data-sprite="{i+1}" aria-hidden="true"></canvas></div>'

def project_url(i):
    return projects[i][0].lower().rstrip('-')+'.html'

def card(i):
    repo,name,tag,stack,desc,*_ = projects[i]
    return f'''<a href="{project_url(i)}" data-category="{tag}">{art(i)}
    <article><h3>{name}</h3><p>{desc}</p><small>{stack}</small></article></a>'''

def entry(post):
    i,date,slug,title,desc,_ = post
    return f'''<a class="entry" href="{slug}.html"><small>{projects[i][1]}　·　<time>{date}</time></small>
    <h3>{title}</h3><p>{desc}</p></a>'''

def heading(title,url,label):
    return f'<div class="heading"><h2>{title}</h2><a href="{url}.html">{label} →</a></div>'

def banner(label,title,desc):
    return f'<div class="banner"><small>{label}</small><h1>{title}<i></i></h1><p>{desc}</p></div>'

order = sorted(range(len(projects)), key=lambda i: projects[i][0] != 'Whyfail')
cards = [card(i) for i in order]
entries = ''.join(map(entry,posts))
featured = heading('精选项目','projects','所有项目')+'<div class="cards">'+''.join(cards[:3])+'</div>'
featured += '<section class="recent">'+heading('开发笔记','blog','个人博客')+entries+'</section>'
home = (root/'_src/home.html').read_text().replace('@featured',featured)
page('index','index','个人主页','像素游戏、开发工具与视觉分词实验。',home)

intro = '从农场里的四季到终端里的提交历史，点开卡片查看实现细节和源码。'
filters = ''.join(f'<button data-filter="{tag}" aria-pressed="{str(tag=="全部").lower()}">{tag}</button>'
                  for tag in ['全部','游戏','开发工具','人工智能'])
page('projects','projects','项目展示',intro,banner('PROJECTS','项目展示',intro)+
     f'<div class="filters">{filters}</div><div class="cards collection">{"".join(cards)}</div>')
intro = '记录做项目时遇到的小问题，以及我用来验证答案的方法。'
page('blog','blog','个人博客',intro,'<div class="reading">'+banner('BLOG','开发笔记',intro)+entries+'</div>')

for i,(repo,name,tag,stack,desc,detail,result) in enumerate(projects):
    example = '''
    <h2>试一次环境诊断</h2>
    <p>使用 uv 安装时，包名是 <code>whyfail-dev</code>，安装后的命令是 <code>whyfail</code>。PyPI 上的同名包 <code>whyfail</code> 属于另一个项目。</p>
    <pre><code>uv tool install whyfail-dev
whyfail env --module numpy</code></pre>
    <p>如果出错的脚本叫 <code>train.py</code>，可以用下面的命令运行它。调整解释器后再执行一次，对照诊断结果和脚本退出状态。</p>
    <pre><code>whyfail -- python train.py</code></pre>''' if repo == 'Whyfail' else ''
    related = ''.join(entry(p) for p in posts if p[0]==i)
    page(project_url(i)[:-5],'projects',name,desc,f'''
    <div class="reading"><a class="back" href="projects.html">← 所有项目</a>
    <div class="feature">{art(i)}<div><small>{tag}</small><h1>{name}</h1><p>{stack}</p></div></div>
    <h2>项目简介</h2><p>{desc}</p><p>{detail}</p><h2>使用体验</h2><p>{result}</p>{example}
    <div class="actions"><a class="btn primary" href="{base}{repo}">查看源码 ↗</a></div>{related}</div>''')
for i,date,slug,title,desc,body in posts:
    page(slug,'blog',title,desc,f'''
    <div class="reading"><a class="back" href="blog.html">← 全部文章</a>
    <small>{date}　·　semiconductor007</small><h1>{title}</h1>{body}
    <div class="actions"><a class="btn" href="{project_url(i)}">相关项目 · {projects[i][1]} →</a></div></div>''')

items = ''.join(f'''<section><a href="{project_url(i)}"><h3>{name}</h3></a><small>{stack}</small><p>{detail}</p></section>'''
                for i in order for _,name,_,stack,_,detail,_ in [projects[i]])
page('resume','resume','在线简历','semiconductor007 的技术方向与公开项目经历。',f'''
<div class="reading resume"><div class="heading"><small>在线简历</small>
<button id="print" class="btn">打印 / 保存 PDF</button></div>
<h1>semiconductor007</h1><p>软件开发 · 游戏开发 · 机器学习</p>
<a class="cv" href="{base}">github.com/semiconductor007</a>
<h2>技术方向</h2><p>使用 C++ 和 Qt 开发桌面游戏，使用 Rust 编写终端工具。机器学习项目涉及 Python 视觉模型实验，以及用 Vue 和 TypeScript 搭建实验结果比较界面。</p>
<h2>项目经历</h2>{items}</div>''')
