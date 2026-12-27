(() => {
  const pairs = [
    ['العربية','Arabic'],['أصلنا — أرشيف الألقاب التونسية','Our Roots — Tunisian Surname Archive'],['التنقل الرئيسي','Main navigation'],
    ['الرئيسية','Home'],['استكشف تونس','Explore Tunisia'],['اكتشف لقباً','Browse surnames'],['العب وتعلّم','Play and learn'],['أضف لقباً','Add a surname'],['إعدادات الذكاء الاصطناعي','AI settings'],
    ['أرشيف الألقاب التونسية','Tunisian surname archive'],['تراث تونس وذاكرتها','Tunisian heritage and memory'],['اكتشف اسمك...','Discover your name...'],['واكتشف جذورك','and explore your roots'],
    ['رحلة في ألقاب العائلات التونسية، حكاياتها، والأماكن التي تحفظ آثارها.','Explore Tunisian family names, their stories, and the places connected to them.'],
    ['ابحث عن لقب عائلي','Search a family name'],['مثال: بن عياد، بورقيبة، نويرة','For example: Ben Ayed, Bourguiba, Nouira'],['اكتشف تونس','Explore Tunisia'],['مصدر الصورة','Photo source'],
    ['استكشف الأرشيف','Explore the archive'],['استكشف','Explore'],['خريطة تونس التفاعلية وأقاليمها','Interactive map of Tunisia and its regions'],['اكتشف ارتباطات الألقاب بالمدن ←','Explore surname connections to cities →'],
    ['العب','Play'],['تحديات قصيرة من تاريخ تونس','Short challenges about Tunisian history'],['اختبر معلوماتك واجمع النقاط ←','Test your knowledge and earn points →'],['اكتشف','Discover'],['معاني الأسماء وسياقها التاريخي','Name meanings and historical context'],['ابحث في الأرشيف ←','Search the archive →'],
    ['أرشيف الذاكرة التونسية','Archive of Tunisian memory'],['الأسماء بالعربية واللاتينية','Names in Arabic and Latin script'],['مصادر موثّقة لكل سجل','Sources documented for every record'],
    ['اكتشف حكايات الأسماء','Explore the stories behind names'],['ألقاب من الأرشيف','Surnames in the archive'],['تصفية الألقاب','Filter surnames'],['كل الألقاب','All surnames'],['التاريخ','History'],['الأعمال','Business'],
    ['من سجلات الأرشيف','From the archive'],['حكاية لقب','A surname story'],['اختر لقباً لاكتشاف ما توثقه المصادر.','Choose a surname to see what the sources document.'],['↑ العودة إلى الألقاب','↑ Back to surnames'],
    ['ذاكرة تونس في دقائق','Tunisian history in a minute'],['تحدّي اليوم','Today’s challenge'],['جهّزنا لك سؤالاً قصيراً من سجلات الأرشيف.','Here is a short question from the archive.'],['سؤال جديد','New question'],['نقاطك','Your points'],
    ['إعدادات المساعد الذكي','AI assistant settings'],['جارٍ تحميل إعدادات المساعد…','Loading assistant settings…'],['الذكاء الاصطناعي المحلي','Local AI'],['شغّل نموذج Qwen3 على جهازك عبر Ollama دون رصيد API.','Run Qwen3 on your computer with Ollama. No API credits required.'],['تشغيل المساعد المحلي','Connect local assistant'],['OpenAI API','OpenAI API'],['ربط مفتاح API يتطلب توفر رصيد.','Connecting an API key requires available credits.'],['مفتاح API الخاص','Private API key'],['أدخل المفتاح','Enter your key'],['تحقق واتصل','Verify and connect'],
    ['تشير المدن إلى أشخاص موثقين في المصادر. تشابه الألقاب لا يثبت قرابة عائلية.','Cities refer to people documented in sources. Shared surnames do not prove family relationships.'],
    ['Map Explorer — Tunisian Archive','مستكشف الخريطة — أرشيف الألقاب التونسية'],['Add a name — Tunisian Archive','أضف لقباً — أرشيف الألقاب التونسية'],['Tunisian Archive','أرشيف تونس'],['Family name collection','مجموعة الألقاب العائلية'],['Directory','الألقاب'],['Map explorer','مستكشف الخريطة'],['Add a name','أضف لقباً'],
    ['Geographic collection','الألقاب والمدن'],['Search a family name to explore documented city connections and public sources.','ابحث عن لقب لاستكشاف المدن المرتبطة به والمصادر العامة.'],['Search a surname','ابحث عن لقب'],['Try Bourguiba, Ben Ayed or نويرة','مثال: بورقيبة، بن عياد، نويرة'],['Region','المنطقة'],['All Tunisia','كل تونس'],['Explore the historical timeline','استكشف الخط الزمني التاريخي'],['Dates mentioned in archive claims. Select an entry to inspect its source.','تواريخ واردة في سجلات الأرشيف. اختر قيداً لعرض مصدره.'],['Tunisia map','خريطة تونس'],['Tunisia','تونس'],['OpenStreetMap of Tunisia','خريطة تونس من OpenStreetMap'],
    ['Markers show approximate city centers associated with public records. They do not establish family origins or addresses. Map data © OpenStreetMap contributors.','تُظهر العلامات مراكز المدن التقريبية المرتبطة بسجلات عامة، ولا تثبت أصل العائلة أو عناوينها. بيانات الخريطة © OpenStreetMap.'],['Archive record','سجل الأرشيف'],['Choose a name','اختر لقباً'],['Search above to view its documented places and sources.','ابحث أعلاه لعرض الأماكن والمصادر الموثقة.'],['Public-source research','البحث في المصادر العامة'],['Search Wikipedia for candidate articles, then ask local Ollama to summarize them. Name matches can be unrelated.','ابحث عن مقالات محتملة في ويكيبيديا، ثم اطلب من Ollama تلخيصها. قد تتشابه الأسماء لأشخاص غير مرتبطين.'],['Search public articles','ابحث في المقالات العامة'],['Summarize with Ollama','لخّص باستخدام Ollama'],
    ['Archive contribution','إضافة إلى الأرشيف'],['Add a family name','أضف لقباً عائلياً'],['Search Wikipedia, add source excerpts when needed, and review the Ollama draft before saving.','ابحث في ويكيبيديا، وأضف مقتطفات من المصادر عند الحاجة، ثم راجع مسودة Ollama قبل الحفظ.'],['Surname to research','اللقب المراد البحث عنه'],['Enter a Tunisian surname','أدخل لقباً تونسياً'],['Alternative spelling (optional)','تهجئة بديلة (اختياري)'],['e.g. Lassis','مثال: Lassis'],['For rare names, add a public source and a short excerpt from the original page.','للألقاب النادرة، أضف مصدراً عاماً ومقتطفاً قصيراً من الصفحة الأصلية.'],['Search the web in a new tab ↗','ابحث في الويب في تبويب جديد ↗'],['Source URL (optional)','رابط المصدر (اختياري)'],['Source excerpt (optional)','مقتطف من المصدر (اختياري)'],['Paste relevant text from the source page','الصق النص المرتبط باللقب من صفحة المصدر'],['Research and draft','ابحث وأنشئ مسودة'],['Review before saving','راجع قبل الحفظ'],['Check every statement against its linked source. A matching name does not establish a family relationship.','تحقق من كل معلومة بمقارنتها مع مصدرها. تشابه الأسماء لا يثبت وجود قرابة.'],['Summary','الملخص'],['Claims and sources','المعلومات ومصادرها'],['Documented cities','المدن الموثقة'],['Select only cities explicitly supported by the sources.','اختر المدن التي تذكرها المصادر بوضوح فقط.'],['Candidate articles','مقالات محتملة'],['I reviewed the claims and city associations.','راجعت المعلومات والارتباطات بالمدن.'],['Save to archive','احفظ في الأرشيف'],
    ['Selected record','السجل المختار'],['Research status','حالة البحث'],['Meaning and linguistic origin','المعنى والأصل اللغوي'],['Historical origin','الأصل التاريخي'],['Tunisian geographical origin','الارتباط الجغرافي في تونس'],['Ancestral origin before Tunisia','الأصل العائلي قبل تونس'],['Migration history','تاريخ الهجرة'],['Sources and reliability','المصادر ودرجة موثوقيتها'],['Sources and evidence','المصادر والأدلة'],['Origin','الأصل'],['Ask Ollama about origin','اسأل Ollama عن الأصل'],['Uses Qwen locally through Ollama.','يستخدم Qwen محلياً عبر Ollama.'],['Documented places','أماكن موثّقة'],['Unknown','غير محدد'],['Public records','مصادر عامة'],['Show documented places on map','اعرض الأماكن الموثقة على الخريطة'],['No mapped city in this record','لا توجد مدينة مرسومة لهذا السجل'],['City center only. This does not show a family’s location.','تُعرض مراكز المدن فقط. لا تشير الخريطة إلى موقع عائلة.'],['Ask about this record','اسأل عن هذا السجل'],['What do we know about this name?','ماذا نعرف عن هذا اللقب؟'],['Ask','اسأل'],['Checking the record…','جارٍ التحقق من السجل…'],['Local record lookup','بحث محلي في السجل'],['AI answer','إجابة المساعد'],['Asking local AI…','جارٍ سؤال المساعد المحلي…'],['Checking Ollama…','جارٍ التحقق من Ollama…'],['Local AI connected. Select a profile and click Ask.','اتصل المساعد المحلي. اختر لقباً واضغط «اسأل».'],['Local AI connected · Ollama','المساعد المحلي متصل · Ollama'],['Verifying with OpenAI…','جارٍ التحقق من OpenAI…'],['Connected. Select a profile and click Ask.','تم الاتصال. اختر لقباً واضغط «اسأل».'],['AI connected for this server session','المساعد متصل لهذه الجلسة'],['AI key configured · Ask a question in any profile','المفتاح جاهز · يمكنك طرح سؤال من أي ملف لقب'],['AI key not configured · Local lookup is available. See README for setup.','لم يُضف مفتاح · البحث المحلي متاح. راجع دليل التشغيل.'],['AI configuration unavailable.','إعدادات المساعد غير متاحة.'],['No matching record.','لا يوجد سجل مطابق.'],['No matching archive records.','لا توجد سجلات مطابقة في الأرشيف.'],['Loading dates…','جارٍ تحميل التواريخ…'],['No dated claims in this selection.','لا توجد معلومات مؤرخة في هذا الاختيار.'],['Searching Wikipedia…','جارٍ البحث في ويكيبيديا…'],['No candidate articles found.','لم يُعثر على مقالات محتملة.'],['Ollama is reviewing the records…','يراجع Ollama السجلات…'],['No supported claims were drafted. Try another spelling.','لم تُنشأ معلومات مدعومة. جرّب تهجئة أخرى.'],['Searching public articles and drafting with Ollama. This may take a few minutes…','جارٍ البحث في المقالات العامة وإنشاء مسودة باستخدام Ollama. قد يستغرق ذلك بضع دقائق…'],['Draft ready. Review the sources below.','المسودة جاهزة. راجع المصادر أدناه.'],['Remove claim','احذف المعلومة'],['Claim text','نص المعلومة'],['Claim source','مصدر المعلومة'],['Saved. ','تم الحفظ. '],['Open map explorer','افتح مستكشف الخريطة'],['No mapped city coordinates are available for this record.','لا تتوفر إحداثيات مدينة لهذا السجل.'],['Local AI could not respond. Check that Ollama is running and the model is installed.','تعذّرت إجابة المساعد المحلي. تحقق من تشغيل Ollama وتثبيت النموذج.'],
    ['Ariana','أريانة'],['Béja','باجة'],['Ben Arous','بن عروس'],['Bizerte','بنزرت'],['Gabès','قابس'],['Gafsa','قفصة'],['Jendouba','جندوبة'],['Kairouan','القيروان'],['Kasserine','القصرين'],['Kébili','قبلي'],['Le Kef','الكاف'],['Mahdia','المهدية'],['Manouba','منوبة'],['Médenine','مدنين'],['Monastir','المنستير'],['Nabeul','نابل'],['Sfax','صفاقس'],['Sidi Bouzid','سيدي بوزيد'],['Siliana','سليانة'],['Sousse','سوسة'],['Tataouine','تطاوين'],['Tozeur','توزر'],['Tunis','تونس'],['Zaghouan','زغوان'],
    ['Greater Tunis','تونس الكبرى'],['North','الشمال'],['North-East','الشمال الشرقي'],['North-West','الشمال الغربي'],['Sahel','الساحل'],['Central','الوسط'],['South-West','الجنوب الغربي'],['South-East','الجنوب الشرقي'],
    ['Business','الأعمال'],['History','التاريخ']
  ];
  const enToAr = new Map();
  for (const [first, second] of pairs) {
    if (/[\u0600-\u06ff]/.test(first)) enToAr.set(second, first);
    else enToAr.set(first, second);
  }
  const arToEn = new Map([...enToAr].map(([en, ar]) => [ar, en]));
  let language = localStorage.getItem('tunisianArchiveLanguage') || 'ar';
  function translateValue(value) {
    const trimmed = value.trim();
    const lead = value.match(/^\s*/)[0], tail = value.match(/\s*$/)[0];
    let translated = language === 'ar' ? enToAr.get(trimmed) : arToEn.get(trimmed);
    if (!translated && language === 'en') {
      let match = trimmed.match(/^(\d+) لقباً في الأرشيف$/);
      if (match) translated = `${match[1]} archive names`;
      match = trimmed.match(/^ما المدينة المرتبطة في السجلات بالشخص المعروف بلقب «(.+)»؟$/);
      if (match) translated = `Which city is associated in the archive with the person known as “${match[1]}”?`;
      match = trimmed.match(/^أحسنت! (.+) مذكورة في السجل المرتبط بهذا الشخص\.$/);
      if (match) translated = `Correct! ${match[1]} is listed in the record for this person.`;
      match = trimmed.match(/^الإجابة الموثقة هي (.+)\. راجع المصادر في ملف اللقب\.$/);
      if (match) translated = `The documented answer is ${match[1]}. See the sources in the surname profile.`;
    }
    return translated ? lead + translated + tail : value;
  }
  function apply() {
    document.documentElement.lang = language;
    document.documentElement.dir = language === 'ar' ? 'rtl' : 'ltr';
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      if (walker.currentNode.parentElement?.closest('#language-toggle')) continue;
      const oldValue = walker.currentNode.nodeValue;
      const newValue = translateValue(oldValue);
      if (oldValue !== newValue) walker.currentNode.nodeValue = newValue;
    }
    document.querySelectorAll('[placeholder],[aria-label],[title]').forEach(el => {
      for (const attr of ['placeholder','aria-label','title']) if (el.hasAttribute(attr)) el.setAttribute(attr, translateValue(el.getAttribute(attr)));
    });
    document.title = translateValue(document.title);
    const toggle = document.querySelector('#language-toggle');
    if (toggle) {
      const label = language === 'ar' ? 'English' : 'العربية';
      const ariaLabel = language === 'ar' ? 'Switch language to English' : 'غيّر اللغة إلى العربية';
      if (toggle.textContent !== label) toggle.textContent = label;
      if (toggle.getAttribute('aria-label') !== ariaLabel) toggle.setAttribute('aria-label', ariaLabel);
    }
  }
  document.querySelector('#language-toggle')?.addEventListener('click', () => {
    language = language === 'ar' ? 'en' : 'ar';
    localStorage.setItem('tunisianArchiveLanguage', language);
    apply();
  });
  apply();
  new MutationObserver(() => apply()).observe(document.body, {subtree:true, childList:true, characterData:true});
})();
