"""Generate static English and Chinese pages. Standard library only."""
import json,html,zlib
from pathlib import Path
base=Path(__file__).resolve().parent
out=base
papers=json.loads((base/'_publications.json').read_text())
years=sorted({p['year'] for p in papers},reverse=True)
esc=lambda t:html.escape(str(t),quote=True)
url='https://cz277-thu.github.io/'
cv='Chao-Zhang-CV.pdf'
thu=['https://web.ee.tsinghua.edu.cn/zhangchao1/en/index/8507/list/index.htm','https://web.ee.tsinghua.edu.cn/zhangchao1/zh_CN/index.htm']
titles=['Chao Zhang 张超 · Tsinghua University','张超 Chao Zhang · 清华大学电子工程系']
mail='cz277@tsinghua.edu.cn'
icons={
'mail':'<rect x="2" y="4.5" width="20" height="15" rx="2"/><path d="m3 6 9 7 9-7"/>',
'file':'<path d="M5 2h9l5 5v15H5z M14 2v6h5 M9 12h6m-6 4h6"/>',
'link':'<path d="M6 18 18 6M6 6h12v12"/>',
'next':'<path d="M3 12h17m-7-7 7 7-7 7"/>',
'up':'<path d="M12 21V4m-7 7 7-7 7 7"/>',
'search':'<circle cx="10.5" cy="10.5" r="6.8"/><path d="m16 16 5 5"/>',
'mark':'<path d="M1 12h2l2-4 2 9 3-15 3.5 20L16 6l2.5 10 2.5-6 1 2h1"/>',
'linkedin':'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M7.5 11v6m0-10v.45M11.5 17v-6m0 3q0-3 2.75-3T17 14v3"/>'
}
def icon(key):
    return f'<svg aria-hidden="true" class="ico {key}" viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icons[key]}</svg>'
def ext(link,label,arrow=False):
    return f'<a href="{esc(link)}" target="_blank" rel="noopener">{label}{icon("link") if arrow else ""}</a>'
def t(en,zh):return zh if cn else en
def asset(name):
    # Give each revision a distinct browser cache key.
    return f'{name}?v={zlib.crc32((base/name).read_bytes()):08x}'
def header(archive):
    en='publications.html' if archive else 'index.html'
    zh='publications-zh.html' if archive else 'zh.html'
    title=(t('Publications · ','论文目录 · ') if archive else '')+titles[cn]
    desc=t('Chao Zhang is an associate professor of electronic engineering at Tsinghua University. His group studies multimodal AI, speech, brain activity and physiological signals.','张超，清华大学电子工程系副教授、博士生导师。研究方向包括多模态语音与语言处理、计算认知神经科学、脑与生理信号基础模型。') if not archive else t('Research papers, preprints and technical reports by Chao Zhang and collaborators. Browse by year, title, author or venue.','张超与合作者的论文、预印本和技术报告，可按年份、题名、作者或发表刊会查找。')
    canonical=url+(zh if cn else en if archive else '')
    return f'''<!doctype html>
<html lang="{t('en','zh-CN')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{url+(en if archive else '')}">
<link rel="alternate" hreflang="zh-CN" href="{url+zh}">
<meta property="og:title" content="{title}">
<meta property="og:type" content="website">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{url}chao-zhang-hd.jpg">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{asset('styles.css')}">
<script src="{asset('site.js')}" defer></script>
</head>
<body id="top">
<a href="#main" class="skip">{t('Skip to content','跳至正文')}</a>
<div class="page">
<header>
<a class="wordmark" href="{home if archive else '#top'}">{icon('mark')}{t('Chao Zhang','张超')}</a>
<nav aria-label="{t('Main','主导航')}">
<a href="{home if archive else ''}#research">{t('Research','研究')}</a>
<a href="{pubs}" {'aria-current="page"' if archive else ''}>{t('Publications','论文')}</a>
<a href="{home if archive else ''}#background">{t('Background','经历')}</a>
<a class="language" hreflang="{t('zh-CN','en')}" lang="{t('zh-CN','en')}" href="{t(zh,en)}">{t('中文','EN')}</a>
</nav>
</header>
<main id="main">
'''
def footer():
    return f'''</main>
<footer><span>© 2026 {t('Chao Zhang','张超')}</span>{ext(thu[cn],t('Tsinghua profile','清华教师主页'),True)}<a href="#top">{t('Back to top','回到顶部')}{icon('up')}</a></footer>
</div>
</body>
</html>\n'''
def profile():
    name=t('Chao Zhang <span lang="zh-CN">张超</span>','张超 <span lang="en">Chao Zhang</span>')
    bio=t('''<p>I study how machines interpret speech, music and everyday sounds, and how they use visual cues in conversation. My group also develops foundation models for brain and physiological signals.</p>
<p>I am a Principal Investigator at Shanghai AI Laboratory and an Honorary Associate Professor at University College London.</p>''','''<p>我研究如何让机器理解语音、音乐和环境声，并结合视觉线索参与对话。我的团队也研究计算认知神经科学，开发面向脑信号和生理信号的基础模型。</p>
<p>我同时担任上海人工智能实验室课题负责人、伦敦大学学院脑科学部荣誉副教授。</p>''')
    return f'''<section id="about" class="profile" aria-labelledby="name">
<div class="identity">
<h1 id="name">{name}</h1>
<p class="position">{t('Associate Professor','副教授、博士生导师')}<span>·</span>{ext(thu[cn],t('Tsinghua University','清华大学电子工程系'))}</p>
</div>
<img class="portrait" src="chao-zhang-scholar.jpg" srcset="chao-zhang-scholar.jpg 256w, chao-zhang-hd.jpg 744w" sizes="(max-width:550px) 20.24vw, (max-width:700px) 18.48vw, (max-width:850px) calc(22.09vw - 9.4px), min(201px, 20.68vw - 8.8px)" width="256" height="256" alt="{t('Chao Zhang','张超')}" fetchpriority="high">
<div class="bio">{bio}</div>
<div class="contacts">
<a href="mailto:{mail}">{icon('mail')}{mail}</a>
{ext(cv,icon('file')+t('CV','简历'))}
{ext('https://www.linkedin.com/in/chao-zhang-7a626834',icon('linkedin')+'LinkedIn')}
</div>
</section>
'''
def selected():
    items=[
    ('p001',1,1749,721,t('Towards general auditory intelligence','通用听觉智能'),t('How can a single model recognise sounds, generate audio and follow a conversation? Our review examines what these tasks have in common.','一个模型如何既能辨认声音、生成音频，又能参与对话？这篇综述梳理了三类任务背后的共同问题。'),['Figure']),
    ('p170',1,1055,649,t('ELLSA 2 · Speech, expressions and gestures','ELLSA 2 · 语音、表情与手势'),t('ELLSA 2 listens and speaks at the same time, coordinating facial expressions and gestures with both sides of a conversation.','ELLSA 2 能够一边听一边说，并根据对话双方的语音实时调整表情和手势。'),['Code','Figure']),
    ('p058',2,1430,552,t('BrainOmni · A shared model for EEG and MEG','BrainOmni · 脑电与脑磁的统一模型'),t('BrainOmni learns from electrical and magnetic recordings of the brain, even when different devices place sensors in different locations.','不同设备的传感器数量和位置各异。BrainOmni 用同一个模型学习脑电和脑磁信号的共同表征。'),['Code & models','Figure'])]
    res=f'''<section id="research" aria-labelledby="work">
<div class="section-title"><h2 id="work">{t('Selected research','代表性研究')}</h2><a class="more" href="{pubs}">{t('All publications','全部论文')}{icon('next')}</a></div>'''
    for id,number,width,height,title,description,extras in items:
        p=next(p for p in papers if p['id']==id)
        venue='arXiv '+t('preprint','预印本') if id=='p170' else p['venueDetail']
        links=ext(p['paper'],t('Paper','论文'),True)
        fig=p['feature']
        image=esc(fig['image'])
        caption=t(f'Figure {number}', f'图 {number}')
        alt=t(fig['alt'],{
            'p001':'听觉语言模型在声音理解、生成、视听感知与全双工对话中的应用。',
            'p170':'ELLSA 2 利用对话双方的语音特征同步生成语音、手势与表情的模型架构。',
            'p058':'BrainOmni 的训练框架，用脑信号分词器和交叉注意力模型预测被遮挡的信号。'
        }[id])
        attrs=f'href="{image}" data-figure data-source="{esc(p["paper"])}" data-title="{esc(title)} · {caption}" data-alt="{esc(alt)}"'
        for key in extras:
            if key=='Figure':links+=f'<a {attrs}>{caption}</a>'
            else:links+=ext(dict(p['links'])[key],t(esc(key),'代码' if key=='Code' else '代码与模型'),True)
        res+=f'''
<article class="work" id="{id}">
<a class="paper-figure" {attrs} aria-label="{t('Enlarge','放大')} {caption} · {esc(title)}"><img width="{width}" height="{height}" src="{image}" alt="{esc(alt)}" decoding="async" loading="lazy"></a>
<div>
<p class="venue">{venue} <span>·</span> {p['year']}</p>
<h3>{ext(p['paper'],title)}</h3>
<p class="summary">{description}</p>
<div class="links">{links}</div>
</div></article>'''
    return res+'\n</section>\n'
def background():
    jobs=[
        ('2022–',t('Tsinghua University','清华大学'),t('Department of Electronic Engineering<br>Associate Professor since December 2025<br>Previously Assistant Professor','电子工程系，2025 年 12 月起任副教授，此前任助理教授')),
        ('2024–',t('Shanghai AI Laboratory','上海人工智能实验室'),t('Principal Investigator','课题负责人')),
        ('2022–',t('University College London','伦敦大学学院'),t('Honorary Associate Professor, Faculty of Brain Sciences','脑科学部荣誉副教授')),
        ('2021–2022','Google',t('Senior Research Scientist, Google Assistant','Google Assistant 高级研究科学家')),
        ('2017–',t('University of Cambridge','剑桥大学'),t('Visiting Fellow since 2021<br>Research Associate, 2017–2021','2021 年起任访问研究员，2017 至 2021 年任研究助理')),
        ('2018–2021',t('JD.com AI Research','京东 AI 研究院'),t('Consultant and speech team co-lead','顾问、语音团队联合负责人'))]
    education=[
        ('2012–2017',t('University of Cambridge','剑桥大学'),t('PhD in Information Engineering','信息工程博士')),
        ('2009–2012',t('Tsinghua University','清华大学'),t('MSc in Computer Science and Technology','计算机科学与技术硕士')),
        ('2005–2009',t('Tsinghua University','清华大学'),t('BEng in Computer Science and Technology','计算机科学与技术学士'))]
    def timeline(title,items):
        return f'<div><h3>{title}</h3>\n<dl>'+''.join(f'<div><dt>{d+(t("present","至今") if d.endswith("–") else "")}</dt><dd><strong>{a}</strong>{role}</dd></div>\n' for d,a,role in items)+'</dl></div>'
    return f'''<section id="background" aria-labelledby="bg">
<div class="section-title"><h2 id="bg">{t('Background','个人经历')}</h2>{ext(cv,t('Curriculum vitae','个人简历')+' (PDF)',True)}</div>
<div class="history">{timeline(t('Appointments','工作经历'),jobs)}{timeline(t('Education','教育经历'),education)}</div>
</section>\n'''
def modal():
    return f'''<dialog aria-labelledby="fig-caption" id="figure-dialog">
<div class="modal-bar"><h2 id="fig-caption"></h2><form method="dialog"><button aria-label="{t('Close','关闭')}" autofocus>×</button></form></div>
<img alt="" id="diagram">
<a id="full-image" target="_blank" rel="noopener">{t('Full-size image','查看原尺寸图片')}{icon('link')}</a>
<a id="source" target="_blank" rel="noopener">{t('View original paper','查看原论文')}{icon('link')}</a>
</dialog>\n'''
def archive():
    options=''.join(f'<option value="{y}">{y}</option>' for y in years)
    res=f'''<section class="catalogue">
<h1>{t('Publications','论文目录')}</h1>
<p class="intro">{t('Articles, conference papers, preprints and technical reports','期刊与会议论文、预印本及技术报告')} <span>·</span> {min(years)}–{max(years)}</p>
<div id="filters" hidden>
<label class="search-box">{icon('search')}<input aria-label="{t('Search publications','搜索论文')}" type="search" placeholder="{t('Search by title, author or venue','搜索题名、作者或刊会')}" autocomplete="off"></label>
<select aria-label="{t("Publication year","年份")}" id="year"><option value="">{t("All years","全部年份")}</option>{options}</select>
<button type="button" id="clear">{t('Reset','重置')}</button>
</div>
<p id="count" role="status" aria-live="polite"></p>
<noscript><nav class="yearlinks">'''+ ' '.join(f'<a href="#y{y}">{y}</a>' for y in years)+'''</nav></noscript>'''
    label={'Programme':'会议日程','Abstract':'摘要','Poster':'海报','Proceedings':'会议论文集','Code':'代码','Code & data':'代码与数据','Code & models':'代码与模型','Model':'模型','Dataset':'数据集','Open access':'开放全文','Demo':'演示'}
    for year in years:
        res+=f'\n<section class="year" data-year="{year}" id="y{year}"><h2>{year}</h2>\n<ol>\n'
        for p in papers:
            if p["year"]!=year: continue
            dest=p.get('paper') or f'{cv}#page={p["page"]}'
            links=ext(dest,(t('Paper','论文') if 'paper' in p else t('CV entry','简历条目')),True)
            for key,addr in p.get('links',[]):links+=ext(addr,esc(t(key,label.get(key,key))),True)
            f=p.get('feature')
            if f and f.get('image'):links+=f'<a href="{f["image"]}" data-figure data-title="{esc(f["title"])}" data-alt="{esc(f["alt"])}" data-source="{dest}">{t("Figure","论文原图")}{icon("link")}</a>'
            feature=(f'<details><summary>{t("Overview","英文简介")}</summary><p lang="en">{esc(f["description"])}</p></details>' if f else '')
            res+=f'''<li id="{p['id']}"><h3 lang="en">{ext(dest,esc(p["title"]))}</h3>
<p class="authors" lang="en">{esc(p["authors"])}</p>
<div class="details"><span class="venue">{esc(p["venueDetail"])} · {year}</span><div class="links">{links}</div></div>
{feature}</li>\n'''
        res+='</ol></section>'
    return res+'\n</section>\n'
for cn in [False,True]:
    home=t('index.html','zh.html')
    pubs=t('publications.html','publications-zh.html')
    (out/home).write_text(header(False)+profile()+selected()+background()+modal()+footer())
    (out/pubs).write_text(header(True)+archive()+modal()+footer())
