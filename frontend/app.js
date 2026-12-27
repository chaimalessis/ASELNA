const results = document.querySelector('#results');
const detail = document.querySelector('#detail');
const search = document.querySelector('#search');
let selected = null;
let requestNumber = 0;
let activeFilter = 'all';
let galleryPhotos = [];
let galleryIndex = 0;
let galleryTimer;
let galleryPaused = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
let quizScore = 0;
let quizAnswer = '';
let quizDone = false;
function showPhoto(index) {
  if (!galleryPhotos.length) return;
  galleryIndex = (index + galleryPhotos.length) % galleryPhotos.length;
  const photo = galleryPhotos[galleryIndex];
  const image = document.querySelector('#gallery-image');
  image.src = '/photos/' + encodeURIComponent(photo.file);
  image.alt = 'مشهد من ' + photo.city;
  document.querySelector('#gallery-city').textContent = photo.city;
  const credit = document.querySelector('#gallery-credit');
  credit.textContent = photo.author + ' · ' + photo.license;
  credit.href = photo.source;
  document.querySelector('.gallery-caption').hidden = false;
}
function resetGalleryTimer() {
  clearInterval(galleryTimer);
  document.querySelector('#gallery-pause').textContent = galleryPaused ? '▶' : 'Ⅱ';
  document.querySelector('#gallery-pause').setAttribute('aria-label', galleryPaused ? 'تشغيل عرض الصور' : 'إيقاف عرض الصور مؤقتاً');
  if (!galleryPaused && galleryPhotos.length > 1) galleryTimer = setInterval(() => showPhoto(galleryIndex + 1), 6000);
}
fetch('/photos.json').then(r => r.ok ? r.json() : []).then(photos => {
  galleryPhotos = photos;
  if (photos.length) { showPhoto(0); resetGalleryTimer(); }
}).catch(() => {});
document.querySelector('#gallery-prev').addEventListener('click', () => { showPhoto(galleryIndex - 1); resetGalleryTimer(); });
document.querySelector('#gallery-next').addEventListener('click', () => { showPhoto(galleryIndex + 1); resetGalleryTimer(); });
document.querySelector('#gallery-pause').addEventListener('click', () => { galleryPaused = !galleryPaused; resetGalleryTimer(); });
function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}
async function request(url, options) {
  const response = await fetch(url, options);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || 'Request failed');
  return data;
}
function showProfile(item) {
  selected = item.id;
  document.querySelectorAll('.entry').forEach(b => b.setAttribute('aria-pressed', String(Number(b.dataset.id) === selected)));
  detail.replaceChildren(element('p', 'Research status', 'eyebrow'), element('h2', item.name + ' · ' + item.arabic), element('p', item.summary),
    element('h3', 'Meaning and linguistic origin'), element('p', item.origin));
  for (const [heading, value] of [
    ['Historical origin', item.historical_origin],
    ['Tunisian geographical origin', item.tunisian_geographical_origin],
    ['Ancestral origin before Tunisia', item.ancestral_origin],
    ['Migration history', item.migration_history],
    ['Sources and reliability', item.sources_reliability],
  ]) {
    if (value) detail.append(element('h3', heading), element('p', value));
  }
  if (/not (been )?established|unknown/i.test(item.origin)) {
    const askOrigin = element('button', 'اسأل Ollama عن الأصل', 'map-button');
    askOrigin.type = 'button';
    const response = element('p');
    response.setAttribute('aria-live', 'polite');
    askOrigin.addEventListener('click', async () => {
      askOrigin.disabled = true;
      response.textContent = 'جارٍ سؤال المساعد المحلي…';
      try {
        const data = await request('/api/ask-local', {method:'POST', headers:{'Content-Type':'application/json'},
          body:JSON.stringify({id:item.id, question:'What does the supplied evidence establish about the origin of the surname ' + item.name + '? Identify missing evidence.'})});
        response.textContent = data.answer;
      } catch (error) { response.textContent = error.message; }
      finally { askOrigin.disabled = false; }
    });
    detail.append(askOrigin, element('p', 'يستخدم Qwen محلياً عبر Ollama.', 'tag'), response);
  }
  detail.append(element('h3', 'Documented places'), element('p', item.places.join('، ') || 'Unknown'));
  if (item.documents?.length) {
    detail.append(element('h3', 'Sources and evidence'));
    for (const source of item.documents) {
      const box = element('div', undefined, 'claim');
      box.append(element('span', source.kind, 'tag'));
      if (source.url) {
        const link = element('a', source.title);
        link.href = source.url;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        box.append(link);
      } else box.append(element('strong', source.title));
      if (source.excerpt) box.append(element('p', source.excerpt));
      detail.append(box);
    }
  } else {
    detail.append(element('h3', 'Public records'));
    for (const claim of item.claims) {
      const box = element('div', undefined, 'claim');
      box.append(element('span', claim.category, 'tag'), element('p', claim.text));
      if (claim.url) {
        const link = element('a', claim.source);
        link.href = claim.url;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        box.append(link);
      } else box.append(element('strong', claim.source));
      detail.append(box);
    }
  }
  if (item.places.length) {
    const mapButton = element('button', 'عرض الأماكن الموثّقة على الخريطة');
    mapButton.type = 'button';
    mapButton.className = 'map-button';
    const mapArea = element('div', undefined, 'map-area');
    mapButton.addEventListener('click', async () => {
      mapButton.disabled = true;
      try {
        const data = await request('/api/map?id=' + item.id);
        if (!data.places.length) {
          mapArea.textContent = 'لا تتوفر إحداثيات مدينة لهذا السجل.';
          return;
        }
        const select = element('select');
        select.setAttribute('aria-label', 'المدينة الموثّقة');
        data.places.forEach(p => {
          const option = element('option', p.city);
          option.value = p.city;
          select.append(option);
        });
        const frame = element('iframe');
        frame.title = 'خريطة المدينة من OpenStreetMap';
        frame.loading = 'lazy';
        frame.className = 'city-map';
        const note = element('p', 'تُعرض مراكز المدن فقط، ولا تشير الخريطة إلى موقع عائلة.');
        const update = () => { frame.src = data.places.find(p => p.city === select.value).embed; };
        select.addEventListener('change', update);
        mapArea.replaceChildren(select, frame, note);
        update();
        mapButton.hidden = true;
      } catch (error) { mapArea.textContent = error.message; }
      finally { mapButton.disabled = false; }
    });
    detail.append(mapButton, mapArea);
  }
  const form = element('form');
  const label = element('label', 'اسأل عن هذا السجل');
  label.htmlFor = 'question';
  const input = element('input');
  input.id = 'question';
  input.required = true;
  input.maxLength = 500;
  input.placeholder = 'ماذا نعرف عن هذا اللقب؟';
  const button = element('button', 'اسأل');
  const output = element('p');
  output.style.whiteSpace = 'pre-wrap';
  output.setAttribute('aria-live', 'polite');
  form.append(label, input, button, output);
  form.addEventListener('submit', async event => {
    event.preventDefault();
    button.disabled = true;
    output.textContent = 'جارٍ البحث في السجل…';
    try {
      const data = await request('/api/ask', {method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({id:item.id, question:input.value})});
      output.textContent = (data.mode === 'local' ? 'بحث محلي في السجل\n' : 'إجابة المساعد\n') + data.answer;
    } catch (error) { output.textContent = error.message; }
    finally { button.disabled = false; }
  });
  detail.append(form);
}
async function nextQuiz() {
  const question = document.querySelector('#quiz-question');
  const options = document.querySelector('#quiz-options');
  const result = document.querySelector('#quiz-result');
  options.replaceChildren();
  result.textContent = '...';
  quizDone = false;
  try {
    const data = await request('/api/surnames');
    const candidates = data.items.filter(item => item.places.length);
    const cities = [...new Set(candidates.flatMap(item => item.places))];
    if (!candidates.length || cities.length < 3) throw new Error();
    const item = candidates[Math.floor(Math.random() * candidates.length)];
    quizAnswer = item.places[0];
    const choices = [...new Set([quizAnswer, ...cities.filter(c => c !== quizAnswer).sort(() => Math.random() - .5).slice(0, 2)])].sort(() => Math.random() - .5);
    question.textContent = 'ما المدينة المرتبطة في السجلات بالشخص المعروف بلقب «' + item.name + '»؟';
    result.textContent = '';
    choices.forEach(city => {
      const button = element('button', city);
      button.addEventListener('click', () => {
        if (quizDone) return;
        quizDone = true;
        options.querySelectorAll('button').forEach(b => { b.disabled = true; if (b.textContent === quizAnswer) b.classList.add('correct-answer'); });
        if (city === quizAnswer) {
          quizScore += 1;
          document.querySelector('#quiz-score').textContent = quizScore;
          result.textContent = 'أحسنت! ' + quizAnswer + ' مذكورة في السجل المرتبط بهذا الشخص.';
        } else result.textContent = 'الإجابة الموثقة هي ' + quizAnswer + '. راجع المصادر في ملف اللقب.';
      });
      options.append(button);
    });
  } catch { question.textContent = 'لا توجد سجلات مكانية كافية لإعداد سؤال الآن.'; result.textContent = ''; }
}
document.querySelector('#quiz-next').addEventListener('click', nextQuiz);
nextQuiz();
async function load() {
  const current = ++requestNumber;
  try {
    const data = await request('/api/surnames?q=' + encodeURIComponent(search.value));
    if (current !== requestNumber) return;
    const items = data.items.filter(item => activeFilter === 'all' || item.claims.some(c => c.category === activeFilter));
    results.replaceChildren();
    document.querySelector('#count').textContent = items.length + ' لقباً في الأرشيف';
    for (const item of items) {
      const button = element('button', undefined, 'entry');
      const initial = element('span', item.name[0], 'initial');
      initial.setAttribute('aria-hidden', 'true');
      const text = element('span', undefined, 'entry-text');
      text.append(element('span', item.name, 'entry-name'), element('span', item.arabic, 'entry-meta'));
      button.append(initial, text);
      button.dataset.id = item.id;
      button.setAttribute('aria-pressed', String(item.id === selected));
      button.addEventListener('click', () => {
        showProfile(item);
        if (window.matchMedia('(max-width: 850px)').matches) {
          document.querySelector('#profile').scrollIntoView({behavior: 'smooth', block: 'start'});
        }
      });
      results.append(button);
    }
    if (!items.some(item => item.id === selected)) {
      if (items.length) showProfile(items[0]);
      else {
        selected = null;
        detail.replaceChildren(element('h2', 'الملف التعريفي'), element('p', 'لا توجد سجلات مطابقة لهذا البحث.'));
      }
    }
  } catch (error) {
    if (current === requestNumber) results.replaceChildren(element('p', error.message));
  }
}
search.addEventListener('input', load);
document.querySelectorAll('[data-filter]').forEach(button => {
  button.addEventListener('click', () => {
    activeFilter = button.dataset.filter;
    document.querySelectorAll('[data-filter]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    load();
  });
});
document.querySelector('#settings-link').addEventListener('click', () => {
  document.querySelector('#ai-settings').open = true;
});
document.querySelector('#local-connect').addEventListener('click', async event => {
  const button = event.currentTarget;
  const result = document.querySelector('#local-result');
  button.disabled = true;
  result.textContent = 'جارٍ التحقق من Ollama…';
  try {
    await request('/api/connect-local', {method:'POST'});
    result.textContent = 'تم الاتصال بالمساعد المحلي. اختر لقباً ثم اضغط «اسأل».';
    document.querySelector('#ai-status').textContent = 'المساعد المحلي متصل · Ollama';
  } catch (error) { result.textContent = error.message; }
  finally { button.disabled = false; }
});
document.querySelector('#connect-form').addEventListener('submit', async event => {
  event.preventDefault();
  const input = document.querySelector('#api-key');
  const result = document.querySelector('#connect-result');
  const button = event.currentTarget.querySelector('button');
  button.disabled = true;
  result.textContent = 'جارٍ التحقق من الاتصال…';
  try {
    await request('/api/connect', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({key:input.value})});
    input.value = '';
    result.textContent = 'تم الاتصال. اختر لقباً ثم اضغط «اسأل».';
    document.querySelector('#ai-status').textContent = 'المساعد متصل لهذه الجلسة';
  } catch (error) { result.textContent = error.message; }
  finally { button.disabled = false; }
});
request('/api/ai-status').then(status => {
  document.querySelector('#ai-status').textContent = status.provider === 'ollama' ? 'المساعد المحلي متصل · Ollama' : status.configured
    ? 'مفتاح المساعد جاهز · يمكنك طرح سؤال من ملف أي لقب'
    : 'لم يُضف مفتاح للمساعد · البحث المحلي متاح. راجع دليل التشغيل.';
}).catch(() => {
  document.querySelector('#ai-status').textContent = 'تعذّر تحميل إعدادات المساعد.';
});
load();
