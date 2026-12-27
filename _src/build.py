import json, html, sys
import os; R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
apps = {json.loads(l)['app']: json.loads(l) for l in open(f'{R}/_src/apps.jsonl')}
SHOW = 'https://dev-sitex1322616033.wixdev-sites.org/'
demo = {
 'polls': SHOW+'poll-maker', 'quiz-maker': SHOW+'quiz-maker', 'meme-maker': SHOW+'meme-maker',
 'launch-countdown': SHOW+'launch-countdown', 'seasonal-effects': 'https://dev-sitex-1203479084.wix-dev-sites.org/',
 'pricing-tables': SHOW+'pricing-tables', 'quote-calculator': SHOW+'quote-calculator',
 'testimonials-wall': SHOW+'testimonials-wall', 'before-after': SHOW+'before-after', 'qr-codes': SHOW+'qr-code-generator',
 'faq-accordion': SHOW+'faq-accordion', 'data-tables': SHOW+'data-tables', 'property-listings': SHOW+'property-listings',
 'accessibility-widget': 'https://dev-sitex-2077286960.wixdev-sites.org/',
 'content-protection': SHOW+'no-copy',
 'age-verification': 'https://dev-sitex1322616033.wixdev-sites.org/age-check',
 'country-blocker': 'https://dev-sitex1322616033.wixdev-sites.org/country-blocker',
 'number-counter': SHOW+'number-counter',
 'logo-carousel': SHOW+'logo-carousel',
 'cookie-consent': 'https://dev-sitex1152262229.wix-development-sites.org/',
 'site-search': 'https://dev-sitex-78249339.wix-dev-sites.org/',
 'schema-markup': 'https://dev-sitex1322616033.wixdev-sites.org/schema-markup',
 'pdf-flipbook': SHOW+'pdf-flipbook',
 'event-calendar': SHOW+'event-calendar',
 'whatsapp-button': SHOW+'whatsapp-button',
 'popup-builder': SHOW+'popups',
 'product-reviews': 'https://dev-sitex-43948409.wixdev-sites.org/product-page/ceramic-flower-vase',
 'store-booster': 'https://dev-sitex-43948409.wixdev-sites.org/product-page/foaming-facial-cleanser',
 'form-builder': SHOW+'form-builder',
 'slideshow': SHOW+'slideshow',
 'live-chat': SHOW+'live-chat',
 'spin-wheel': SHOW+'spin-wheel',
 'text-animation': SHOW+'text-animation',
 'job-board': SHOW+'job-board',
 'league-table': SHOW+'league-table',
 'ai-product-images': SHOW+'ai-product-photos',
 'ai-blog-writer': SHOW+'ai-blog-writer',
 'payment-button': SHOW+'payment-button',
 'timeline': SHOW+'timeline',
 'affiliate-program': 'https://dev-sitex-43948409.wixdev-sites.org/partners',
 'product-options': 'https://wix-dev-sites.wixsite.com/dev-sitex2091576516/product-page/stainless-steel-water-bottle',
 'charts-graphs': SHOW+'charts',
 'site-translation': 'https://wix-dev-sites.wixsite.com/dev-sitex1267130764',
 'product-personalizer': 'https://wix-dev-sites.wixsite.com/dev-sitex-585697721/product-page/minimalist-tote-bag',
 'rental-calendar': 'https://dev-sitex1322616033.wixdev-sites.org/vacation-rental',
}
groups = [
 ('Engage your visitors', ['polls', 'quiz-maker', 'meme-maker', 'launch-countdown', 'seasonal-effects', 'whatsapp-button', 'popup-builder', 'live-chat', 'spin-wheel', 'text-animation']),
 ('Sell and build trust', ['pricing-tables', 'quote-calculator', 'testimonials-wall', 'before-after', 'qr-codes', 'number-counter', 'logo-carousel', 'product-reviews', 'store-booster', 'product-options', 'product-personalizer', 'form-builder', 'rental-calendar', 'slideshow', 'job-board', 'ai-product-images', 'ai-blog-writer', 'payment-button', 'affiliate-program']),
 ('Organize information', ['faq-accordion', 'data-tables', 'property-listings', 'accessibility-widget', 'content-protection', 'age-verification', 'cookie-consent', 'country-blocker', 'site-search', 'schema-markup', 'site-translation', 'pdf-flipbook', 'event-calendar', 'league-table', 'timeline', 'charts-graphs']),
]
assert sorted(sum((g[1] for g in groups), [])) == sorted(apps), 'every app in exactly one group'
e = html.escape
def card(a):
    d = apps[a]
    return f'''      <article class="app">
        <img src="img/{d.get('img', a)}.png" alt="" width="64" height="64" loading="lazy">
        <div>
          <h3>{e(d['name'])}</h3>
          <p>{e(d['teaser'])}</p>
          <div class="links"><a class="btn" href="https://www.wix.com/app-market/{d['id']}">App Market</a><a href="{demo[a]}">Live demo</a></div>
        </div>
      </article>'''
sections = '\n'.join(f'''    <section>
      <h2>{e(t)}</h2>
      <div class="grid">
{chr(10).join(card(a) for a in ids)}
      </div>
    </section>''' for t, ids in groups)
n = len(apps)
page = open(f'{R}/_src/template.html').read().replace('{{SECTIONS}}', sections).replace('{{N}}', str(n))
open(f'{R}/index.html', 'w').write(page)
print('ok', n)
