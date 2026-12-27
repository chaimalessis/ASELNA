const draftForm = document.querySelector('#discover-form');
const panel = document.querySelector('#draft-panel');
const status = document.querySelector('#draft-status');
let draft = null;
function updateSearchLink() {
  const name = document.querySelector('#spelling').value.trim() || document.querySelector('#new-name').value.trim();
  document.querySelector('#web-search').href = 'https://www.google.com/search?q=' + encodeURIComponent(name + ' surname Tunisia');
}
document.querySelector('#new-name').addEventListener('input', updateSearchLink);
document.querySelector('#spelling').addEventListener('input', updateSearchLink);
function make(tag, text) {
  const el = document.createElement(tag);
  if (text !== undefined) el.textContent = text;
  return el;
}
function showFullValueOnHover(field) {
  const sync = () => { field.title = field.value; };
  sync();
  field.oninput = sync;
}
async function post(url, body) {
  const r = await fetch(url, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)});
  const data = await r.json();
  if (!r.ok) throw new Error(data.error || 'Request failed');
  return data;
}
function sourceLink(article) {
  const a = make('a', article.title);
  a.href = article.url;
  a.target = '_blank';
  a.rel = 'noopener noreferrer';
  return a;
}
function render(d) {
  draft = d;
  document.querySelector('#draft-title').textContent = d.name;
  document.querySelector('#draft-summary').value = d.summary;
  showFullValueOnHover(document.querySelector('#draft-summary'));
  document.querySelector('#reviewed').checked = false;
  document.querySelector('#save-status').textContent = '';
  const claims = document.querySelector('#draft-claims');
  claims.replaceChildren();
  d.claims.forEach(c => {
    const box = make('div');
    box.className = 'claim';
    const text = make('input');
    text.className = 'claim-text';
    text.value = c.text;
    showFullValueOnHover(text);
    text.maxLength = 600;
    text.required = true;
    text.setAttribute('aria-label', 'Claim text');
    const source = make('select');
    source.className = 'claim-source';
    source.setAttribute('aria-label', 'Claim source');
    d.articles.forEach(a => {
      const option = make('option', a.title);
      option.value = a.url;
      source.append(option);
    });
    source.value = c.url;
    const remove = make('button', 'Remove claim');
    remove.type = 'button';
    remove.addEventListener('click', () => box.remove());
    box.append(text, source, remove);
    claims.append(box);
  });
  const cities = document.querySelector('#draft-cities');
  cities.replaceChildren();
  d.availableCities.sort().forEach(city => {
    const label = make('label');
    const check = make('input');
    check.type = 'checkbox';
    check.value = city;
    check.checked = d.places.includes(city);
    label.append(check, document.createTextNode(' ' + city + ' '));
    cities.append(label);
  });
  const articles = document.querySelector('#draft-articles');
  articles.replaceChildren();
  d.articles.forEach(a => {
    const box = make('div');
    box.className = 'claim';
    box.append(sourceLink(a), make('p', a.text));
    articles.append(box);
  });
  panel.hidden = false;
  document.querySelector('#save-button').disabled = !d.claims.length;
  if (!d.claims.length) document.querySelector('#save-status').textContent = 'No supported claims were drafted. Try another spelling.';
}
draftForm.addEventListener('submit', async event => {
  event.preventDefault();
  const button = document.querySelector('#draft-button');
  button.disabled = true;
  panel.hidden = true;
  status.textContent = 'Searching public articles and drafting with Ollama. This may take a few minutes…';
  try {
    const result = await post('/api/discover', {name:document.querySelector('#new-name').value,
      spelling:document.querySelector('#spelling').value,
      sourceUrl:document.querySelector('#source-url').value.trim(),
      sourceText:document.querySelector('#source-text').value.trim()});
    render(result);
    status.textContent = 'Draft ready. Review the sources below.';
  } catch (error) { status.textContent = error.message; }
  finally { button.disabled = false; }
});
document.querySelector('#review-form').addEventListener('submit', async event => {
  event.preventDefault();
  if (!draft || !document.querySelector('#reviewed').checked) return;
  const button = document.querySelector('#save-button');
  const output = document.querySelector('#save-status');
  const claims = Array.from(document.querySelectorAll('#draft-claims .claim')).map(box => ({
    text:box.querySelector('.claim-text').value, url:box.querySelector('.claim-source').value
  }));
  const places = Array.from(document.querySelectorAll('#draft-cities input:checked')).map(c => c.value);
  button.disabled = true;
  try {
    const data = await post('/api/records', {name:draft.name, summary:document.querySelector('#draft-summary').value, claims, places});
    output.replaceChildren(make('span', 'Saved. '));
    const a = make('a', 'Open map explorer');
    a.href = '/explore';
    output.append(a);
    draft = null;
  } catch (error) { output.textContent = error.message; button.disabled = false; }
});
