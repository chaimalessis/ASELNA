const input = document.querySelector('#name-search');
const suggestions = document.querySelector('#suggestions');
const info = document.querySelector('#record-info');
const map = document.querySelector('#explore-map');
const cities = document.querySelector('#city-buttons');
const researchActions = document.querySelector('#research-actions');
let selected = null;
let searchVersion = 0;
let selectionVersion = 0;
let timer;
const regions = {
  'Greater Tunis':['Tunis','Ariana','Ben Arous','Manouba'],
  'North':['Bizerte'],
  'North-East':['Nabeul','Zaghouan'],
  'North-West':['Béja','Jendouba','Le Kef','Siliana'],
  'Sahel':['Sousse','Monastir','Mahdia'],
  'Central':['Kairouan','Kasserine','Sidi Bouzid'],
  'South-West':['Gafsa','Tozeur','Kébili','Nefta'],
  'South-East':['Sfax','Gabès','Médenine','Tataouine']
};
const regionFilter = document.querySelector('#region-filter');
for (const region of Object.keys(regions)) {
  const option = node('option', region);
  option.value = region;
  regionFilter.append(option);
}
regionFilter.addEventListener('change', search);
function inRegion(item) {
  return !regionFilter.value || item.places.some(city => regions[regionFilter.value].includes(city));
}
document.querySelector('#timeline').addEventListener('toggle', async event => {
  if (!event.currentTarget.open) return;
  const target = document.querySelector('#timeline-entries');
  target.textContent = 'Loading dates…';
  try {
    const data = await json('/api/surnames');
    const entries = [];
    data.items.filter(inRegion).forEach(item => item.claims.forEach(claim => {
      const years = claim.text.match(/\b(?:1[0-9]{3}|20[0-9]{2})\b/g) || [];
      for (const year of new Set(years)) entries.push({year, item, claim});
    }));
    entries.sort((a,b) => Number(a.year) - Number(b.year));
    target.replaceChildren();
    if (!entries.length) target.textContent = 'No dated claims in this selection.';
    for (const entry of entries) {
      const row = node('div', undefined, 'claim');
      const button = node('button', entry.year + ' · ' + entry.item.name);
      button.addEventListener('click', () => selectRecord(entry.item));
      row.append(button, node('p', entry.claim.text), link(entry.claim.source, entry.claim.url));
      target.append(row);
    }
  } catch (error) { target.textContent = error.message; }
});

function node(tag, text, cls) {
  const el = document.createElement(tag);
  if (text !== undefined) el.textContent = text;
  if (cls) el.className = cls;
  return el;
}
async function json(url, options) {
  const response = await fetch(url, options);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || 'Request failed');
  return data;
}
function link(text, href) {
  const a = node('a', text);
  a.href = href;
  a.target = '_blank';
  a.rel = 'noopener noreferrer';
  return a;
}
async function search() {
  const version = ++searchVersion;
  const q = input.value.trim();
  suggestions.replaceChildren();
  if (!q && !regionFilter.value) return;
  try {
    const data = await json('/api/surnames?q=' + encodeURIComponent(q));
    if (version !== searchVersion) return;
    const items = data.items.filter(inRegion);
    if (!items.length) suggestions.textContent = 'No matching archive records.';
    for (const item of items) {
      const button = node('button', item.name + ' · ' + item.arabic);
      button.addEventListener('click', () => selectRecord(item));
      suggestions.append(button);
    }
    if (items.length === 1) selectRecord(items[0]);
  } catch (error) { if (version === searchVersion) suggestions.textContent = error.message; }
}
async function selectRecord(item) {
  const version = ++selectionVersion;
  selected = item;
  info.replaceChildren(node('p', 'Research status', 'eyebrow'), node('h2', item.name + ' · ' + item.arabic),
    node('p', item.summary), node('h3', 'Meaning and linguistic origin'), node('p', item.origin));
  for (const [heading, value] of [
    ['Historical origin', item.historical_origin],
    ['Tunisian geographical origin', item.tunisian_geographical_origin],
    ['Ancestral origin before Tunisia', item.ancestral_origin],
    ['Migration history', item.migration_history],
    ['Sources and reliability', item.sources_reliability],
  ]) {
    if (value) info.append(node('h3', heading), node('p', value));
  }
  if (item.documents && item.documents.length) {
    info.append(node('h3', 'Sources and evidence'));
    item.documents.forEach(d => {
      const block = node('div', undefined, 'claim');
      block.append(node('span', d.kind, 'tag'));
      block.append(d.url ? link(d.title, d.url) : node('strong', d.title));
      if (d.excerpt) block.append(node('p', d.excerpt));
      info.append(block);
    });
  } else if (item.claims.length) {
    info.append(node('h3', 'Public records'));
    item.claims.forEach(c => {
      const block = node('div', undefined, 'claim');
      block.append(node('p', c.text), c.url ? link(c.source, c.url) : node('strong', c.source));
      info.append(block);
    });
  }
  researchActions.hidden = false;
  document.querySelector('#articles').replaceChildren();
  document.querySelector('#research-answer').textContent = '';
  document.querySelector('#summarize').hidden = true;
  cities.replaceChildren();
  map.src = 'https://www.openstreetmap.org/export/embed.html?bbox=7.4%2C30.1%2C11.8%2C37.8&layer=mapnik';
  document.querySelector('#map-location').textContent = 'Tunisia';
  try {
    const data = await json('/api/map?id=' + item.id);
    if (version !== selectionVersion) return;
    for (const place of data.places) {
      const button = node('button', place.city);
      button.addEventListener('click', () => {
        map.src = place.embed;
        document.querySelector('#map-location').textContent = place.city;
        cities.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
      });
      cities.append(button);
    }
    if (cities.firstChild) cities.firstChild.click();
    else document.querySelector('#map-location').textContent = 'No mapped city in this record';
  } catch (error) { document.querySelector('#map-location').textContent = error.message; }
}
input.addEventListener('input', () => {
  clearTimeout(timer);
  ++searchVersion;
  timer = setTimeout(search, 200);
});
document.querySelector('#research').addEventListener('click', async () => {
  if (!selected) return;
  const version = selectionVersion;
  const area = document.querySelector('#articles');
  area.textContent = 'Searching Wikipedia…';
  try {
    const data = await json('/api/research?id=' + selected.id);
    if (version !== selectionVersion) return;
    area.replaceChildren();
    if (!data.articles.length) area.textContent = 'No candidate articles found.';
    for (const article of data.articles) {
      const block = node('div', undefined, 'claim');
      block.append(link(article.title, article.url), node('p', article.text));
      area.append(block);
    }
    document.querySelector('#summarize').hidden = !data.articles.length;
  } catch (error) { if (version === selectionVersion) area.textContent = error.message; }
});
document.querySelector('#summarize').addEventListener('click', async event => {
  if (!selected) return;
  const version = selectionVersion;
  const output = document.querySelector('#research-answer');
  event.currentTarget.disabled = true;
  output.textContent = 'Ollama is reviewing the records…';
  try {
    const data = await json('/api/research-ask', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({id:selected.id, question:'Summarize the documented city connections and candidate articles. Identify uncertainty and do not infer shared lineage or surname origin from a name match.'})});
    if (version === selectionVersion) output.textContent = data.answer;
  } catch (error) { if (version === selectionVersion) output.textContent = error.message; }
  finally { document.querySelector('#summarize').disabled = false; }
});
