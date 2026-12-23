# Cowork. Google Search Console՝ varsine.com

Տեղադրիր ներքևի տեքստը Cowork-ում։

---

Բացիր զննարկիչը։ Ես արդեն մուտք եմ գործել Google-ի և Cloudflare-ի հաշիվներս։ Ոչինչ մի՛ ջնջիր, մի՛ գնիր, DNS-ում ոչ մի առկա գրառում մի՛ փոխիր (միայն նորն ավելացրու, եթե պետք լինի)։ Եթե ինչ-որ բան պարզ չէ կամ սխալ է տալիս, կանգ առ և սքրինշոթով ասա ինձ։

**1. Search Console.** Բացիր https://search.google.com/search-console ։ Ստուգիր՝ varsine.com-ը (Domain կամ https://varsine.com/) արդեն կա՞ property-ների ցանկում։ Եթե կա՝ անցիր 3-րդ քայլին։

**2. Եթե չկա՝ ավելացրու (մեկ անգամ).**
1. «Add property» → «Domain» → `varsine.com` → Continue։
2. Պատճենիր TXT գրառումը (`google-site-verification=...`)։
3. Բացիր https://dash.cloudflare.com → varsine.com → DNS → Records → «Add record». Type՝ TXT, Name՝ `@`, Content՝ պատճենածը, TTL՝ Auto → Save։
4. Վերադարձիր Search Console → Verify։ Եթե չի ստացվում, սպասիր 10 րոպե և նորից փորձիր (առավելագույնը 3 անգամ)։

**3. Sitemap.** Search Console → ձախ մենյու «Sitemaps» → դաշտում գրիր `sitemap.xml` → Submit։ Գրիր, թե ինչ կարգավիճակ է ցույց տալիս։

**4. Request indexing.** Վերևի «Inspect any URL» դաշտում հերթով տեղադրիր այս 2 հասցեն, սպասիր ստուգմանը և սեղմիր «Request indexing».
- `https://varsine.com/ai-marketing-armenia`
- `https://varsine.com/`
Ամեն մեկից հետո սքրինշոթ արա, որտեղ երևում է «Indexing requested»։

**5. Rich Results ստուգում.** Բացիր https://search.google.com/test/rich-results , տեղադրիր `https://varsine.com/ai-marketing-armenia` → Test URL։ Նույնը արա `https://varsine.com/`-ի համար։ Սքրինշոթ արա արդյունքից (պետք է երևա «FAQ»)։

**Վերջում ինձ տուր.**
- varsine.com-ը արդեն կա՞ր, թե՞ ավելացրիր (և verified է՞),
- sitemap-ի կարգավիճակը,
- 2 «Indexing requested» սքրինշոթ,
- Rich Results-ի 2 սքրինշոթ,
- ինչ չստացվեց։
