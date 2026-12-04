// verify-conversion-attribution.mjs — checks the two conversion points carry attribution.
//
// A booked demo is the highest-intent action on the site and used to arrive with no
// idea where the person came from; the contact form posts to an email relay and used
// to arrive as name/email/message alone. Both now carry first touch.
//
// The first check is the one that matters most: /book-demo no longer uses Calendly's
// auto-init, so if the manual init ever breaks, the booking box renders EMPTY. That
// would cost bookings outright, not just data.
//
// This repo has no test runner and no devDependencies; keeping it that way.
//   npm run build && npx --yes http-server dist -p 4321 --silent &
//   CHROME_PATH=... node scripts/verify-conversion-attribution.mjs

import { chromium } from 'playwright';
const BASE='http://127.0.0.1:4321'; let fails=0;
const check=(n,c,d)=>{console.log((c?'  PASS  ':'  FAIL  ')+n+(d?'\n          '+d:''));if(!c)fails++;};
const b = await chromium.launch({ executablePath: process.env.CHROME_PATH });

// CALENDLY_STUB=1: for sandboxes that cannot reach assets.calendly.com. Serves a stand-in
// widget.js whose initInlineWidget renders an iframe carrying the same query parameters
// Calendly's real embed builds from the `utm` object (utm_* and salesforce_uuid). It checks
// what THIS page hands to Calendly, not what Calendly stores; run without it to test the real
// widget. Clearly not the real thing, so a stubbed PASS never stands in for a live check.
if (process.env.CALENDLY_STUB === '1') {
  console.log('NOTE: CALENDLY_STUB=1, Calendly widget is stubbed; checks cover what the page passes to it');
  const STUB = `window.Calendly={initInlineWidget:function(o){var m={utmSource:'utm_source',utmMedium:'utm_medium',
    utmCampaign:'utm_campaign',utmContent:'utm_content',utmTerm:'utm_term',salesforceUuid:'salesforce_uuid'};
    var u=new URL(o.url);var t=o.utm||{};Object.keys(m).forEach(function(k){if(t[k])u.searchParams.set(m[k],t[k]);});
    var f=document.createElement('iframe');f.src=u.toString();o.parentElement.appendChild(f);}};`;
  b.newContext = (orig => async (...a) => { const c = await orig(...a);
    // Answer after 1.5 s, like a real CDN fetch. An instant answer lands before attribution
    // resolves and the page books unattributed (start(null)): a race worth knowing about,
    // but not what these checks are for.
    await c.route('https://assets.calendly.com/**', async r => { await new Promise(z => setTimeout(z, 1500)); return r.request().url().endsWith('.js')
      ? r.fulfill({ status: 200, contentType: 'application/javascript', body: STUB })
      : r.fulfill({ status: 200, contentType: 'text/css', body: '' }); });
    return c; })(b.newContext.bind(b));
}

console.log('\nCalendly — paid click, then book a demo');
let ctx = await b.newContext(); let p = await ctx.newPage();
await p.goto(BASE+'/?utm_source=google&utm_medium=cpc&utm_campaign=brand-q3', {waitUntil:'domcontentloaded'});
await p.waitForTimeout(600);
await p.goto(BASE+'/book-demo/', {waitUntil:'networkidle'});
await p.waitForTimeout(6000);
const iframeSrc = await p.evaluate(()=>{const f=document.querySelector('#calendly-embed iframe');return f?f.src:null;});
check('Calendly widget actually rendered', !!iframeSrc, iframeSrc? iframeSrc.slice(0,72)+'…' : 'NO IFRAME — booking box is empty');
if (iframeSrc) {
  const u = new URL(iframeSrc);
  check('first-touch source reaches the booking', u.searchParams.get('utm_source')==='google', 'utm_source='+u.searchParams.get('utm_source'));
  check('medium + campaign carried', u.searchParams.get('utm_medium')==='cpc' && u.searchParams.get('utm_campaign')==='brand-q3',
    `${u.searchParams.get('utm_medium')} / ${u.searchParams.get('utm_campaign')}`);
  check('rr_vid rides along for the join', !!u.searchParams.get('salesforce_uuid'), 'salesforce_uuid='+String(u.searchParams.get('salesforce_uuid')).slice(0,12)+'…');
  check('utm_content marks the booking page', u.searchParams.get('utm_content')==='book-demo');
}
await ctx.close();

// Outbound email links (outbound-v1-sequence.md) carry utm_content=<arm>-e<n> so a
// booked demo can be traced to its test arm. /book-demo/ used to overwrite it with
// "book-demo", so every booking from an email lost its arm. The arriving utm_content
// must survive; "book-demo" is only the fallback when the visit carried none.
const EMAIL_UTM = 'utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1';
async function bookingSrc(firstUrl, thenBook) {
  const c = await b.newContext(); const pg = await c.newPage();
  await pg.goto(BASE+firstUrl, {waitUntil: thenBook ? 'domcontentloaded' : 'networkidle'});
  if (thenBook) { await pg.waitForTimeout(600); await pg.goto(BASE+'/book-demo/', {waitUntil:'networkidle'}); }
  await pg.waitForTimeout(6000);
  const src = await pg.evaluate(()=>{const f=document.querySelector('#calendly-embed iframe');return f?f.src:null;});
  await c.close();
  return src ? new URL(src) : null;
}

console.log('\nCalendly — email link straight to /book-demo/ keeps its test arm (nv-e1)');
let em = await bookingSrc('/book-demo/?'+EMAIL_UTM+'&utm_content=nv-e1', false);
check('widget rendered', !!em);
check('utm_content is the arriving nv-e1, not "book-demo"', !!em && em.searchParams.get('utm_content')==='nv-e1',
  'utm_content='+(em && em.searchParams.get('utm_content')));
check('source / medium / campaign from the email', !!em && em.searchParams.get('utm_source')==='outreach'
  && em.searchParams.get('utm_medium')==='email' && em.searchParams.get('utm_campaign')==='outbound-v1');
check('rr_vid rides along', !!em && !!em.searchParams.get('salesforce_uuid'));

console.log('\nCalendly — email 2 link, then click through to book (nv-e2)');
em = await bookingSrc('/longitudinal-patient-tracking/?'+EMAIL_UTM+'&utm_content=nv-e2', true);
check('utm_content is nv-e2 after navigating to /book-demo/', !!em && em.searchParams.get('utm_content')==='nv-e2',
  'utm_content='+(em && em.searchParams.get('utm_content')));

console.log('\nCalendly — direct visitor still gets a working booking form');
ctx = await b.newContext(); p = await ctx.newPage();
await p.goto(BASE+'/book-demo/', {waitUntil:'networkidle'});
await p.waitForTimeout(6000);
const direct = await p.evaluate(()=>{const f=document.querySelector('#calendly-embed iframe');return f?f.src:null;});
check('renders for a direct visit', !!direct);
check('falls back to direct/none rather than blank', !!direct && new URL(direct).searchParams.get('utm_source')==='direct',
  direct? 'utm_source='+new URL(direct).searchParams.get('utm_source') : 'n/a');
await ctx.close();

console.log('\nContact form — hidden fields fill on submit');
ctx = await b.newContext(); p = await ctx.newPage();
await p.goto(BASE+'/blog/?utm_source=linkedin&utm_medium=social&utm_campaign=aug', {waitUntil:'domcontentloaded'});
await p.waitForTimeout(600);
await p.goto(BASE+'/contact/', {waitUntil:'networkidle'});
await p.waitForTimeout(800);
check('fields start empty (not stamped at load)', await p.inputValue('[name="first_source"]')==='');
await p.fill('#name','Test'); await p.fill('#email','t@x.com'); await p.fill('#message','hi');
await p.evaluate(()=>{ // capture values at submit without actually posting offsite
  const f=document.getElementById('contact-form');
  f.addEventListener('submit', e=>{ e.preventDefault();
    window.__captured = Object.fromEntries(new FormData(f).entries()); }, false);
});
await p.click('button[type="submit"]');
await p.waitForTimeout(400);
const cap = await p.evaluate(()=>window.__captured);
check('first_source captured', cap.first_source==='linkedin', 'first_source='+cap.first_source);
check('campaign + landing page captured', cap.first_campaign==='aug' && cap.landing_page.includes('/blog'),
  `${cap.first_campaign} / ${cap.landing_page}`);
check('visitor_id captured', !!cap.visitor_id, String(cap.visitor_id).slice(0,12)+'…');
check('submitted_from captured', cap.submitted_from==='/contact/');
check('optional fields present but empty', cap.practice==='' && cap.role==='');
const dl = await p.evaluate(()=>(window.dataLayer||[]).filter(e=>e&&e.event==='contact_form_submit'));
check('contact_form_submit pushed', dl.length===1, JSON.stringify(dl[0]));
await b.close();
console.log('\n'+(fails?`${fails} CHECK(S) FAILED`:'ALL CHECKS PASSED'));
process.exit(fails?1:0);
