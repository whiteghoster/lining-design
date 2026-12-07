import os, json, html
SITE='https://www.anveon.example'   # replace with the real domain, then rebuild
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site'))

def waves():
    p=''.join(f'<path d="M-50 {420+i*26} C 260 {400+i*22}, 430 {40+i*30}, 640 {90+i*30} S 960 {430+i*18}, 1260 {400+i*20}"/>' for i in range(9))
    return f'<svg class="waves" viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{p}</svg>'

def head_block(label,title,lead='',h='h2'):
    return f'<div class="head"><p class="label">{label}</p><{h}>{title}</{h}>'+(f'<p class="lead">{lead}</p>' if lead else '')+'</div>'

def page_hero(label,title,lead,actions=''):
    c={'Solutions':'violet','For Brands':'amber','For Agencies':'pink','Work & Case Studies':'sky','About':'lime','Contact / Submit a Brief':'violet'}.get(label,'')
    return f'<div class="page-hero{" c-"+c if c else ""}">{waves()}<div class="wrap"><p class="label">{label}</p><h1>{title}</h1><p class="lead">{lead}</p>{actions}</div></div>'

def btn(href,text,ghost=False): return f'<a class="btn{" ghost" if ghost else ""}" href="{href}">{text} <span aria-hidden="true">→</span></a>'

def close(title,lead,cta,href):
    return f'<section class="close">{waves()}<div class="wrap"><h2>{title}</h2><p class="lead">{lead}</p><div class="actions">{btn(href,cta)}</div></div></section>'

def steps(items): return '<ol class="steps">'+''.join(f'<li><b>{i:02}</b><h3>{t}</h3><p class="muted">{d}</p></li>' for i,(t,d) in enumerate(items,1))+'</ol>'
def cards(items): return '<div class="grid">'+''.join(f'<div class="card"><h3>{t}</h3><p class="muted">{d}</p></div>' for t,d in items)+'</div>'
def rows(items): return '<div class="rows">'+''.join(f'<div class="row"><h3>{t}</h3><p class="muted">{d}</p></div>' for t,d in items)+'</div>'
def faqs(items): return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)
def sec(body,light=False,id=''): return f'<section class="s{" light" if light else ""}"'+(f' id="{id}"' if id else '')+f'><div class="wrap">{body}</div></section>'

def write(slug,title,desc,body):
    r='../' if slug else ''
    u=lambda s: r+(s+'/' if s else '')+'index.html'
    def nav(s,t,cls=''): return f'<li class="{cls}"><a href="{u(s)}"'+(' aria-current="page"' if s==slug else '')+f'>{t}</a></li>'
    menu=nav('solutions','Solutions')+nav('forbrands','For Brands','route')+nav('foragencies','For Agencies','route')+nav('work','Work')+nav('about','About')+f'<li><a class="btn" href="{u("brief")}">Submit a Brief</a></li>'
    logo=f'<a class="logo" href="{u("")}" aria-label="ANVEON home"><img class="m" src="{r}assets/anveon-mark.png" alt="" width="46" height="26"><img class="w" src="{r}assets/anveon-wordmark.png" alt="ANVEON" width="116" height="14"></a>'
    url=SITE+'/'+(slug+'/' if slug else '')
    ld=''
    if not slug:
        ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":[{"@type":"Organization","name":"ANVEON","url":SITE+"/","logo":SITE+"/assets/anveon-social-share.png"},{"@type":"WebSite","name":"ANVEON","url":SITE+"/"}]})+'</script>'
    body=body.replace('{{','\x00').replace('}}','\x01')
    import re
    body=re.sub('\x00(.*?)\x01',lambda m:(lambda s,_,h: u(s)+('#'+h if h else ''))(*m.group(1).partition('#')),body)
    doc=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ANVEON">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/anveon-social-share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}assets/anveon-favicon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Sora:wght@300;500;600&display=swap">
<link rel="stylesheet" href="{r}assets/styles.css">
<script>document.documentElement.classList.add("js")</script>
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><nav class="wrap nav" aria-label="Main">{logo}<button class="toggle" type="button" aria-expanded="false" aria-controls="menu">Menu</button><ul class="menu" id="menu">{menu}</ul></nav></header>
<main id="main">
{body}
</main>
<footer><div class="wrap"><div class="foot">
<div>{logo}<p class="muted" style="margin-top:18px">Content strategy, production and distribution for brands and agencies.</p></div>
<div><p class="label">Explore</p><ul>{nav('','Home')}{nav('solutions','Solutions')}{nav('work','Work')}{nav('about','About')}</ul></div>
<div><p class="label">Work with us</p><ul>{nav('forbrands','For Brands')}{nav('foragencies','For Agencies')}{nav('brief','Contact / Submit a Brief')}</ul></div>
<div><p class="label">Contact</p><ul><li><a href="{u('brief')}">Send us your brief →</a></li><li class="muted">Email, phone and social links: to be added</li></ul></div>
</div><div class="legal">© 2026 ANVEON · <a href="{u('privacypolicy')}">Privacy Policy</a> · <a href="{u('terms')}">Terms</a></div></div></footer>
<script src="{r}assets/config.js"></script>
<script src="{r}assets/main.js"></script>
</body>
</html>'''
    if slug: os.makedirs(slug,exist_ok=True)
    open((slug+'/' if slug else '')+'index.html','w').write(doc)

PROCESS=[('Discover','We learn your objective, audience, geography, budget and timeline.'),('Plan','We agree messaging, formats, channels, deliverables and approval points.'),('Create & Execute','We produce the assets and coordinate publishing and distribution.'),('Measure & Learn','We report completed work and available metrics, then note what to change next.')]
STANDARDS=[('Approvals','Content and placements are reviewed at agreed checkpoints before they go live.'),('Timelines','Milestones, owners and dependencies are set out in the plan.'),('Placement evidence','Completed placements are recorded with links or screenshots where available.'),('Reporting','We state which metrics are available and where they come from.'),('Brand safety','Suitability of creators, pages and contexts is considered before booking.')]

ticker=''.join(f'<span>{w}</span>' for w in ['Content strategy','Short-form video','Brand films','Campaign creative','Creator partnerships','Regional amplification','Reporting'])
def panel(n,t,d,items,a):
    return f'<article class="panel"><div class="num" aria-hidden="true">{n}</div><div><h3>{t}</h3><p>{d}</p><a class="more" href="{{{{solutions#{a}}}}}">Learn more about {t.lower()} <span aria-hidden="true">→</span></a></div><ul>'+''.join(f'<li>{i}</li>' for i in items)+'</ul></article>'

home=f'''<div class="hero">{waves()}<div class="wrap"><img class="mark" src="assets/anveon-mark.png" alt="ANVEON orange ribbon mark" width="290" height="164">
<p class="label">Content strategy · Production · Distribution</p><h1>Content that <span>travels further.</span></h1>
<p class="lead">We help brands and agencies turn ideas into purposeful content—and connect that content with the audiences that matter. From campaign strategy and creative production to creator partnerships and distribution, ANVEON brings the pieces together to help brands earn attention across relevant digital channels.</p>
<div class="actions">{btn('{{brief#brand}}','Plan a Campaign')}{btn('{{brief#agency}}','Partner with ANVEON',True)}</div></div></div>
<div class="ticker" aria-hidden="true"><div>{ticker}{ticker}</div></div>
{sec('<p class="label" style="margin-bottom:28px">The problem</p><p class="statement">Good creative is only the start. It needs <em>a clear audience</em>, <em>relevant formats</em>, <em>planned distribution</em> and <em>honest reporting</em>.</p>',True)}
{sec(head_block('What we do','Three capabilities. One connected plan.')+'<div class="panels">'+panel('01','Strategy','Decide who the content is for, what it should say and where it should appear.',['Audience research','Campaign planning','Messaging','Content calendar','Channel strategy'],'strategy')+panel('02','Production','Make assets that fit the campaign and the channels they will run on.',['Short-form video','Campaign creative','Brand films','Creator-led content','Editing and repurposing'],'production')+panel('03','Distribution','Put the work in front of relevant audiences and record what happened.',['Creator partnerships','Page placements','Regional amplification','Publishing coordination','Reporting'],'distribution')+'</div>')}
{sec(head_block('Who we work with','Choose your route.')+f'<div class="two"><div class="card route-card"><p class="label">For Brands</p><h3>One plan from idea to audience.</h3><p class="muted">Integrated campaign planning, production and distribution for marketing teams working towards a clear objective.</p><p><a class="more" href="{{{{forbrands}}}}">See how we work with brands →</a></p>{btn("{{brief#brand}}","Plan a Campaign")}</div><div class="card route-card dark"><p class="label">For Agencies</p><h3>More capacity when your campaigns need it.</h3><p class="muted">Specialist execution, additional capacity and white-label fulfilment where agreed.</p><p><a class="more" href="{{{{foragencies}}}}">See how we work with agencies →</a></p>{btn("{{brief#agency}}","Discuss an Agency Partnership")}</div></div>',True)}
{sec(head_block('Process','From first conversation to next steps.')+steps(PROCESS))}
{sec(head_block('Proof','See how we plan a campaign.','We publish client work only with permission. Until then, our sample plan shows how we structure objectives, deliverables and reporting. It is illustrative and is not a client project.')+'<p class="sample">Sample campaign plan</p><div class="actions">'+btn('{{work}}','View the sample plan',True)+'</div>',True).replace('s light','s light proof')}
{sec(head_block('Delivery standards','What you can hold us to.')+rows(STANDARDS))}
{close('Have something worth sharing?','Tell us what you’re planning. We’ll review it for fit and availability.','Submit a Brief','{{brief}}')}'''
write('','ANVEON | Content Strategy, Production and Distribution Partner','ANVEON helps brands and agencies plan, produce and distribute content campaigns across relevant digital channels.',home)

caps=[('strategy','01 · Content strategy','Start with the audience and the objective.',['Audience research','Campaign planning','Messaging','Content calendar','Channel strategy'],'Research depth and outputs are defined in the scope before work begins.'),
('production','02 · Content production','Create assets built for where they will run.',['Short-form video','Campaign creative','Brand films','Creator-led content','Editing','Repurposing'],'Proposals specify asset counts, revisions, formats and usage rights.'),
('distribution','03 · Content distribution','Connect the work with relevant audiences.',['Creator partnerships','Relevant page placements','Regional amplification','Publishing coordination','Reporting'],'We separate deliverables we commit to from performance metrics we can only report.')]
s=page_hero('Solutions','Strategy, production and distribution, connected.','Use one capability or combine all three. Scope depends on your objective, audience, budget and timeline.','<div class="actions">'+btn('{{brief}}','Discuss a Campaign')+'</div>')
for i,(a,l,t,items,g) in enumerate(caps):
    s+=sec(f'<div class="split"><div>{head_block(l,t)}<p><strong>How we scope it:</strong> {g}</p></div><div><p class="label" style="margin-bottom:12px">Possible deliverables</p><ul class="ticks">'+''.join(f'<li>{x}</li>' for x in items)+'</ul></div></div>',i%2==0,a)
s+=close('Not sure where to start?','Share the objective. We’ll help identify which pieces the campaign needs.','Discuss a Campaign','{{brief}}')
write('solutions','Content Strategy, Production and Distribution Services | ANVEON','Audience research and campaign planning, video and creative production, creator partnerships, placements and reporting.',s)

s=page_hero('For Brands','Bring strategy, production, and distribution together.','ANVEON helps marketing teams plan and execute content campaigns around a clear objective. From defining the audience and creating campaign assets to coordinating distribution across relevant channels, we help connect the work into one practical plan.','<div class="actions">'+btn('{{brief#brand}}','Plan a Campaign')+'</div>')
s+=sec(head_block('Use cases','Where we can help.','Each is subject to scope, availability and what can be delivered for your market.')+cards([('Product launches','Coordinate launch messaging, assets and distribution around a date.'),('Brand awareness','Plan content that introduces your brand to a defined audience.'),('Regional campaigns','Shape language, formats and channels for a specific region.'),('Creator-led campaigns','Brief creators, manage approvals and track agreed deliverables.'),('Ongoing content programmes','Keep a steady calendar of planned, produced and published content.')]),True)
s+=sec(head_block('Process','How a campaign runs.')+steps(PROCESS))
s+=sec(head_block('Deliverables','What a scope can include.')+rows([('Plan','Audience definition, messaging, channel plan and content calendar.'),('Assets','Video, creative and creator-led content in agreed counts and formats.'),('Distribution','Creator partnerships, page placements and publishing coordination.'),('Report','Completed placements, evidence and available metrics with their sources.')]),True)
s+=sec('<div class="light-faq">'+head_block('FAQs','Questions brands ask.')+'</div>'+faqs([('Do you guarantee views, sales or virality?','No. We commit to agreed deliverables. Performance metrics are reported where they are available.'),('Can we engage you for only one part?','Yes, you can ask for strategy, production or distribution on its own, if the scope fits.'),('Who owns the content and usage rights?','Ownership, usage rights and duration are set out in each proposal.'),('How is budget decided?','It depends on assets, channels, creators and timeline. Choose “Not decided” in the brief if you need help.'),('Do you work in our industry?','We consider suitable projects across industries and will tell you if a brief is not a fit.')]),True)
s+=close('Planning a campaign?','Tell us the objective, audience and timeline.','Plan a Campaign','{{brief#brand}}')
write('forbrands','Integrated Content Campaigns for Brands | ANVEON','Content strategy, production and distribution for brands, planned around a clear campaign objective.',s)

s=page_hero('For Agencies','Extend your capabilities without building every resource in-house.','ANVEON supports agencies with defined campaign execution across content production and distribution. Engage us for specialist fulfilment, additional capacity, or white-label delivery where agreed.','<div class="actions">'+btn('{{brief#agency}}','Discuss an Agency Partnership')+'</div>')
s+=sec(head_block('Built for','PR, influencer, creator, creative, digital and entertainment campaign teams.')+cards([('Specialist execution','Hand over a defined production or distribution workstream.'),('Additional capacity','Add support during launches and busy periods.'),('White-label delivery','Available where agreed in writing for the engagement.')]),True)
s+=sec(head_block('Partnership workflow','Clear from brief to handover.')+steps([('Share the brief','Send the scope, audience, deadlines and constraints.'),('Agree the scope','Confirm deliverables, rates, roles, confidentiality and cancellation terms.'),('Deliver with approvals','We execute, with sign-off at agreed checkpoints.'),('Report and hand over','You receive deliverables, placement evidence and available metrics.')]))
s+=sec(head_block('Working terms','What we agree with you.')+rows([('Flexible scope','A single deliverable, a campaign workstream or recurring support.'),('Communication','Named contacts, agreed channels and update frequency.'),('Confidentiality','Confidentiality expectations are agreed before sensitive details are shared.'),('Client ownership','Who owns the client relationship, and any direct contact, is set out up front.'),('Partner fulfilment','Where third parties deliver part of the work, we disclose it as the contract or law requires.'),('Reporting and delivery','Format, timing, evidence and replacement rules are defined in the scope.')]),True)
s+=close('Need a delivery partner?','Tell us what your team needs covered.','Discuss an Agency Partnership','{{brief#agency}}')
write('foragencies','White-Label Content Production and Distribution for Agencies | ANVEON','Specialist content production and campaign distribution support for agencies, with white-label delivery where agreed.',s)

plan=[('Client / sector','Fictional consumer brand, used only to illustrate'),('Objective','Introduce a new product to a defined regional audience'),('Audience / geography','Chosen age group, language and cities set at planning'),('Scope','Strategy, short-form production and creator-led distribution'),('Channels / placements','Short-video platforms, creator pages and brand-owned channels'),('Timeline','Illustrative four weeks'),('Deliverables','Campaign plan, content calendar, video assets, placement log, report'),('Verified results','None. This is a sample plan'),('Reporting period','Agreed per campaign'),('Key learning','Recorded after a real campaign, from its evidence')]
table=lambda h,rs:'<div class="table"><table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+f'<th scope="row">{r[0]}</th>'+''.join(f'<td>{x}</td>' for x in r[1:])+'</tr>' for r in rs)+'</tbody></table></div>'
s=page_hero('Work & Case Studies','How we show delivery.','Case studies appear here only with permission and verified information. The examples below are illustrative and do not describe a client or real results.','<div class="actions">'+btn('{{brief}}','Discuss a Similar Campaign')+'</div>')
s+=sec('<div data-case><p class="sample">Sample Campaign Plan</p><div style="height:26px"></div>'+head_block('Illustrative only','A regional product introduction.')+table(['Section','Plan'],plan)+'</div>',True)
s+=sec('<p class="sample">Illustrative Reporting Example</p><div style="height:26px"></div>'+head_block('Not real data','Planned, booked and completed are tracked separately.')+table(['Deliverable','Status','Evidence','Metrics and source'],[('Creator video A','Completed','Post link and screenshot','Platform insights shared by creator'),('Creator video B','Booked','Booking confirmation','Not yet available'),('Page placement','Planned','Not yet available','Not yet available'),('Brand channel edit','Completed','Post link','Brand account analytics')]),True)
s+=close('Have a similar goal?','Share your objective and we’ll review the fit.','Discuss a Similar Campaign','{{brief}}')
write('work','Campaign Delivery Examples and Sample Plan | ANVEON','See an illustrative ANVEON campaign plan and reporting example showing how delivery is planned and evidenced.',s)

s=page_hero('About','Content works better when the pieces connect.','Strategy, production and distribution are often handled separately. ANVEON exists to join them, so what gets made has a clear audience and a plan to reach it.','<div class="actions">'+btn('{{brief}}','Start a Conversation')+'</div>')
s+=sec('<p class="label" style="margin-bottom:28px">Our approach</p><p class="statement">Decide <em>who it is for</em> before deciding what to make. Plan <em>where it will go</em> before production starts.</p>',True)
s+=sec(head_block('Operating model','Strategy, production, distribution.')+cards([('Strategy','Objectives, audience, messaging and channels set the direction.'),('Production','Assets are made to that plan, directly or with suitable partners.'),('Distribution','Publishing and placements are coordinated and recorded.')]))
s+=sec(head_block('Standards','How projects are managed.')+rows([('Project management','Each project has an agreed scope, timeline, contacts and approval path.'),('Approvals','Nothing goes live without the agreed sign-off.'),('Supplier selection','We consider relevance, rates, delivery commitments and reliability.'),('Brand safety','Creators, pages and contexts are reviewed for suitability.'),('Reporting','Completed work is separated from planned work, and metric sources are stated.')]),True)
s+=close('Let’s connect.','Tell us what you’re working on.','Start a Conversation','{{brief}}')
write('about','About ANVEON | Our Approach and Delivery Standards','How ANVEON connects content strategy, production and distribution, and the standards used to manage delivery.',s)

def field(n,label,req=True,kind='text',opts=None,full=False,ph=''):
    rq=' required' if req else ''; d=f' aria-describedby="{n}-err"'
    if opts: c=f'<select id="{n}" name="{n}"{rq}{d}><option value="">Select…</option>'+''.join(f'<option>{o}</option>' for o in opts)+'</select>'
    elif kind=='area': c=f'<textarea id="{n}" name="{n}"{rq}{d} placeholder="{ph}"></textarea>'
    else:
        ac={'name':'name','work_email':'email','company':'organization'}.get(n,'off')
        c=f'<input id="{n}" name="{n}" type="{kind}" autocomplete="{ac}"{rq}{d} placeholder="{ph}">'
    return f'<div class="f{" full" if full else ""}"><label for="{n}">{label}{"" if req else " (optional)"}</label>{c}<span class="err" id="{n}-err" aria-live="polite"></span></div>'
form='<form id="brief-form" novalidate><fieldset>'+field('name','Name')+field('work_email','Work email',kind='email')+field('company','Company / agency')+field('enquiry_type','Enquiry type',opts=['Brand','Agency','Other'])+'</fieldset>'
form+='<fieldset id="only-brand" hidden disabled>'+field('product','Product or category',False,full=True)+'</fieldset>'
form+='<fieldset id="only-agency" hidden disabled>'+field('delivery_model','Delivery model',False,opts=['Specialist fulfilment','Additional capacity','White-label delivery','Not decided'])+field('client_confidential','Is the end client confidential?',False,opts=['Yes','No','Not sure'])+'</fieldset>'
form+='<fieldset>'+field('need','What do you need?',opts=['Strategy','Production','Distribution','Integrated campaign','Agency partnership'])+field('timeline','Timeline',opts=['Urgent','2–4 weeks','1+ month','Ongoing'])+field('campaign_objective','Campaign objective',kind='area',full=True,ph='What should this campaign achieve?')+field('audience_geography','Audience / geography',ph='Region, language, audience segment')+field('budget','Budget',opts=['Under ₹1 lakh','₹1–5 lakh','₹5–15 lakh','Above ₹15 lakh','Not decided'])+field('details','Campaign details',False,kind='area',full=True)+'</fieldset>'
form+='<div class="hp" aria-hidden="true"><label for="website">Leave empty</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>'
form+='<div><label class="check"><input type="checkbox" id="privacy" name="privacy_acknowledged" required aria-describedby="privacy-err"><span>I have read the <a href="{{privacypolicy}}">Privacy Policy</a> and agree that ANVEON may use these details to respond to my enquiry.</span></label><span class="err" id="privacy-err" aria-live="polite"></span></div><div><button class="btn" type="submit">Submit a Brief</button></div></form><div id="result" class="notice" tabindex="-1" role="status" hidden></div>'
s=page_hero('Contact / Submit a Brief','Tell us what you’re planning.','ANVEON will review your brief and respond if the project fits its capabilities and availability.')
s+=sec(f'<div class="doc" style="margin:0 auto;display:grid;gap:24px">{form}<noscript><p>Turn on JavaScript to use this form.</p></noscript></div>',True)
write('brief','Submit a Campaign Brief | ANVEON','Share your campaign objective, audience, budget and timeline, or ask about an agency partnership.',s)

def legal(slug,title,desc,parts):
    b=page_hero('Legal',title,'Draft for legal review. Last updated 4 December 2026.')
    b+=sec('<div class="doc">'+''.join(f'<h2>{h}</h2><p>{t}</p>' for h,t in parts)+'</div>',True)
    write(slug,f'{title} | ANVEON',desc,b)
legal('privacypolicy','Privacy Policy','How ANVEON collects and handles information sent through this website.',[
('What we collect','Details you enter in the brief form: name, work email, company or agency, enquiry type, need, objective, audience, budget, timeline and any other details you add. When a brief is sent, the landing page, referring page and campaign tags from your visit are included.'),
('Why we use it','To review your enquiry, reply to you, understand where enquiries come from and protect the form from spam.'),
('Sharing','Service providers that host the website or process enquiries may handle this information for us. We do not sell it. Suppliers needed to scope your project receive details only as appropriate.'),
('Browser storage and analytics','The site keeps visit source details in your browser session. No analytics service is connected in this version. This policy and any consent controls will be updated before one is added.'),
('Retention','We keep enquiry information only as long as needed for the purposes above or as law requires.'),
('Your choices','You may ask to access, correct or delete your information, or withdraw consent, subject to applicable law.'),
('Contact','The privacy contact email and registered business details will be added before launch.')])
legal('terms','Terms','Terms for using the ANVEON website and submitting enquiries.',[
('Using this website','Information here describes services in general terms and may change.'),
('Enquiries','Submitting a brief does not create a contract or oblige either side to proceed. Services, fees and timelines apply only once agreed in writing.'),
('No performance guarantee','ANVEON does not promise virality, reach, leads, sales or return on investment through this website.'),
('Examples','Sample plans and reporting examples are illustrative and do not describe real clients or results.'),
('Content and marks','Website content and the ANVEON name and logo may not be reused without permission.'),
('Your submissions','Only send information you are entitled to share.'),
('Governing law','To be confirmed by legal review.')])

pages=['','solutions','forbrands','foragencies','work','about','brief','privacypolicy','terms']
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}/{p+"/" if p else ""}</loc></url>\n' for p in pages)+'</urlset>\n')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
