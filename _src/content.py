projects = [
('Clover-Cog','萌芽之地','游戏','C++17 · Qt 6',
 '在五片田地里播种，赶集卖掉收成，攒钱升级农具。每个季节只有七天。',
 '用浇水进度控制作物生长。换季时保留田里的作物，调整生长速度。背包、商店和农具升级让每次收获都能改变第二天的计划。',
 '在游戏里按 Esc 打开演示农场，切换白天与夜晚、季节和四种生长阶段。演示期间原农场暂停，正式存档保持不变。'),
('GiT-TUI','Git-TUI','开发工具','Rust · Ratatui · git2',
 '在终端浏览 Git 提交时间线，定位频繁修改的文件和活跃贡献者。',
 '用 git2 读取本地仓库，借助 Rayon 并行加载仓库概览、贡献者、时间线和文件热点。每个任务单独打开仓库，避免共享可变状态。',
 '通过 Ratatui 面板切换视图，对照修改频率、最近提交和贡献者分布。风险报告给出评分依据，方便沿着具体文件继续调查。'),
('unitok-jittor','Jittor UniTok','人工智能','Python · Jittor',
 '用几何图像观察视觉分词器怎样把连续特征变成离散编号，再重建图像。',
 '通过小型卷积网络编码图像，使用注意力投影调整特征。量化器按通道拆分特征，每组独立查找码本，随后通过解码器重建图像。',
 '从生成几何图像开始，运行训练和评估脚本，对照损失曲线、原图和重建图。这个教学版本只复现核心流程，未做论文规模训练。'),
('AIExpHub-AI-','AIExpHub','开发工具','Vue 3 · TypeScript · Python',
 '把多次训练的参数和指标排进同一张表，选定基准后查看每次实验的变化。',
 '按项目和批次管理实验，通过 JSON 映射模板导入结果。比较页把指标放在行上、实验放在列上，支持固定基准并查看差值。',
 '在工作区勾选多次实验，比较系统指标和自定义指标。表格可导出完整 CSV，图表可单独导出带单位、时间和实验编号的 PNG。'),
('Whyfail','Whyfail','开发工具','Python 3.10+ · CLI · MIT',
 '在失败的命令前加上 whyfail --，追踪报错原因，查看修复建议，再验证结果。',
 '对照 Python 解释器和依赖版本，追踪 Git 代理配置，检查 GPU 驱动与 PyTorch 环境。诊断证据和修复步骤可导出为 JSON。',
 '明明装了 NumPy，运行脚本却提示找不到模块？在原来的终端和目录里检查当前解释器，看看 NumPy 是否装在另一个虚拟环境中。')
]

# 项目序号、日期、文件名、标题、摘要、正文
posts = [
(4,'2026-12-21','whyfail-numpy','NumPy 明明装了，为什么 Python 还说找不到？',
 '用 Whyfail 排查一次导入失败。两个 Python 版本号完全相同，真正的线索藏在路径里。',
 '''<p>在项目目录里执行 <code>python train.py</code>，第一行就报错了。</p>
<pre><code>import numpy as np
ModuleNotFoundError: No module named 'numpy'</code></pre>
<p>这次我没再装一遍 NumPy。我想先弄清楚两件事：刚才是哪个 Python 在跑脚本？装好的 NumPy 又在哪个 Python 里？</p>
<h2>先造一个能复现的错误</h2>
<p>这次实测用的是 macOS、Python 3.12.16 和 Whyfail 0.3.0。为排除训练代码本身的影响，<code>train.py</code> 只做一件事，计算三个数的平均值。</p>
<pre><code>import numpy as np
print(np.mean([2, 4, 6]))</code></pre>
<p>想跟着试，可以在空目录里保存上面这两行，再用 Python 3.12 建两个虚拟环境。把 NumPy 装到项目的 <code>.venv</code>，然后故意激活另一个环境 <code>other</code>。</p>
<pre><code>python3.12 -m venv .venv
python3.12 -m venv other
.venv/bin/python -m pip install numpy==2.2.0
source other/bin/activate
python train.py</code></pre>
<p>最后一行就会触发开头的报错。实际开发里，换个终端窗口，或者从另一个项目切回来，也很容易落到类似的状态。</p>
<h2>让 Whyfail 看一次失败现场</h2>
<p>如果已经有 uv，可以把 Whyfail 作为独立工具安装。注意包名是 <strong>whyfail-dev</strong>，命令名才是 <code>whyfail</code>。PyPI 上名为 <code>whyfail</code> 的包属于另一个项目。</p>
<pre><code>uv tool install whyfail-dev==0.3.0
whyfail --version</code></pre>
<p>回到刚才报错的目录，保持 <code>other</code> 激活，在原命令前加上 <code>whyfail --</code>。下面是实测输出节选，省略了临时目录的绝对路径。</p>
<pre><code>$ whyfail -- python train.py
✗ python train.py (exit 1)
  ModuleNotFoundError: No module named 'numpy'
Root cause · numpy found in another interpreter
  ✗ Active Python: …/other/bin/python (3.12.16)
  ✓ Found 'numpy' in: …/.venv/bin/python (2.2.0)</code></pre>
<p>最后两行最有用。脚本由 <code>other/bin/python</code> 执行，NumPy 2.2.0 却在 <code>.venv/bin/python</code> 里。两个环境用的都是 Python 3.12.16，单看 <code>python --version</code> 根本分不出来。</p>
<blockquote><strong>不方便重跑时，用 <code>whyfail env --module numpy</code>。</strong> 双横线后的命令会真的执行。如果原命令会启动长时间训练、写入数据或推送代码，先单独检查环境。命令参数也可能保存在本地重跑记录中，别把密钥写进去。</blockquote>
<p>在这个例子里，单独检查还给出了两条线索。<code>ENV_VENV_MISMATCH</code> 提醒我当前环境和项目环境不同，<code>ENV_MODULE_ELSEWHERE</code> 则说明在其他解释器里找到了目标模块。两条放在一起，下一步就很明确了。</p>
<h2>只换解释器，再跑同一个脚本</h2>
<p>Whyfail 会列出修复建议，具体改动由你决定。这里依赖已经装在项目指定的环境里，给 <code>other</code> 再装一份，反而会掩盖选错环境的问题。先直接指定解释器试一下。</p>
<pre><code>$ .venv/bin/python train.py
4.0</code></pre>
<p>结果符合预期。接下来激活项目环境，让最初那条不带路径的命令也能正常工作。</p>
<pre><code>$ source .venv/bin/activate
$ python train.py
4.0</code></pre>
<h2>为什么脚本跑通了，验证却说无法确定？</h2>
<p>捕获失败时，Whyfail 会保存一份检查记录。我在原目录里先用 <code>--no-rerun</code> 只复查环境，再用 <code>--yes</code> 明确允许重跑这个只计算平均值的脚本。</p>
<pre><code>$ whyfail verify --no-rerun
Environment · inconclusive
Command not rerun · python train.py

$ whyfail verify --yes
Environment · inconclusive
✓ Command passed · python train.py</code></pre>
<p>这两行回答的是不同问题。<strong>环境对比</strong>需要可比的前后记录。这次换了 Python 解释器，工具无法据此断言旧环境里的问题消失了。<strong>命令验证</strong>则看原命令在当前环境能否成功退出。这次它通过了，手动运行也确实得到了 4.0。</p>
<p>如果我现在切回 <code>other</code>，报错还会回来。这也解释了为什么这次可以结束排查：目标是让项目用自己的 Python 跑起来，另一个环境完全可以保持原样。</p>
<p>下次遇到类似报错，先对照解释器路径和包的位置。只有确认目标环境确实缺少依赖时，再按项目的依赖清单安装。其他场景的用法可以查阅 <a class="cv" href="https://github.com/semiconductor007/Whyfail#readme">Whyfail 使用说明 ↗</a>。</p>'''),
(0,'2026-12-20','seasons','春天的最后一天，还能种胡萝卜吗？',
 '用一块田算一遍《萌芽之地》的换季规则，看看什么时候能收获。',
 '''<h2>日历走了一天，作物长了多少？</h2>
<p>《萌芽之地》里，每季只有七天。胡萝卜适合春秋两季，需要四个生长日。春末播种时，最容易算错的地方是把四个生长日直接当成四个日历日。</p>
<p>游戏会保留换季前种下的作物。适季浇一次水算一个生长日，非适季要累计浇两天才算一个生长日。漏浇的那天没有进度。</p>
<h2>从春季第七天开始算</h2>
<p>假设不用肥料，每天都浇水。春季最后一天播种并浇水，过夜后先拿到一个生长日。进入夏天，还差三个生长日，刚好需要六次浇水。</p>
<table><thead><tr><th>完成浇水并过夜</th><th>累计生长日</th></tr></thead><tbody><tr><td>春 7 日</td><td>1 / 4</td></tr><tr><td>夏 2 日</td><td>2 / 4</td></tr><tr><td>夏 4 日</td><td>3 / 4</td></tr><tr><td>夏 6 日</td><td>4 / 4</td></tr></tbody></table>
<p>所以夏季第七天醒来，就可以空手收获两份胡萝卜。要是急着回笼金币，四季都适宜的小麦只需要三个生长日。</p>
<h2>午夜是一条值得单独测试的边界</h2>
<p>同一块田，一次在午夜前睡觉，一次等到凌晨再睡。两次醒来都应该只结算一次。检查晨报和地块进度，就能找出跨过午夜又在起床时多算一天的问题。</p>'''),
(1,'2026-12-20','git-hotspots','改动最多的文件，值得先重构吗？',
 '给 Git 热点榜上的第一名做一次小调查，先看时间线，再看改动内容。',
 '''<h2>同样是三十次修改</h2>
<p>假设一个仓库里，依赖锁文件和订单状态模块都被改了三十次。前者可能跟着依赖升级自动生成，后者可能每周都要修一次边界条件。单看次数，两者并列第一，安排代码审查时却很难把它们排在一起。</p>
<h2>从面板回到提交</h2>
<p>在 Git-TUI 的文件热点页挑出一个路径，先看最近修改时间，再去时间线找对应的提交。想只读这一个文件的历史，可以在仓库根目录执行下面的命令，把示例路径换成实际路径。</p>
<pre><code>git log -10 --oneline -- src/order.rs
git log -5 -p -- src/order.rs</code></pre>
<p>第一行快速浏览最近十条提交说明。第二行把范围缩到五次，展开每次具体改动。留意重复出现的判断条件，也看看某次大批量格式化是否抬高了文件的排名。</p>
<h2>最后再看谁熟悉它</h2>
<p>如果同一段逻辑一再被修补，而且总由同一个人处理，我会先为最常出错的分支补一个回归测试，再请另一位维护者一起读。若变化都来自自动更新，就把精力留给下一个文件。</p>
<p>提交历史能告诉我们去哪里看。真正决定要不要重构的，是读完差异后能否指出一个反复出现、可以复现的问题。</p>''')
]
