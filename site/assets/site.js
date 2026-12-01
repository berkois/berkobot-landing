const menu = document.querySelector('.menu');
const navigation = document.querySelector('#navigation');

menu.addEventListener('click', () => {
  const expanded = menu.getAttribute('aria-expanded') === 'true';
  menu.setAttribute('aria-expanded', String(!expanded));
  navigation.classList.toggle('open', !expanded);
});

for (const link of navigation.querySelectorAll('a')) {
  link.addEventListener('click', () => {
    menu.setAttribute('aria-expanded', 'false');
    navigation.classList.remove('open');
  });
}

const tabs = [...document.querySelectorAll('[role="tab"]')];

function activate(tab, focus = false) {
  for (const item of tabs) {
    const selected = item === tab;
    item.setAttribute('aria-selected', String(selected));
    item.tabIndex = selected ? 0 : -1;
    document.getElementById(item.getAttribute('aria-controls')).hidden = !selected;
  }
  if (focus) tab.focus();
}

tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => activate(tab));
  tab.addEventListener('keydown', (event) => {
    const rtl = document.documentElement.dir === 'rtl';
    const moves = { ArrowRight: rtl ? -1 : 1, ArrowLeft: rtl ? 1 : -1 };
    let next;
    if (event.key === 'Home') next = 0;
    else if (event.key === 'End') next = tabs.length - 1;
    else if (event.key in moves) next = (index + moves[event.key] + tabs.length) % tabs.length;
    else return;
    event.preventDefault();
    activate(tabs[next], true);
  });
});

const form = document.querySelector('#brief');
if (form) {
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const data = new FormData(form);
    const message = ['name', 'business', 'message'].map(key => data.get(key).trim()).filter(Boolean);
    if (!data.get('name').trim() || !data.get('message').trim()) return;
    const url = new URL(form.dataset.wa);
    url.searchParams.set('text', [form.dataset.intro, ...message].join('\n'));
    window.location.assign(url.href);
  });
}
